# z108 cross-lab hostile review: COMPLEX (Opus)

Target: commit `4cfd75957`, files `notes/z108/COMPLEX.md`, `scripts/z108_complex.py`, `data/z108/complex/check.txt`
(read via `git show`; no checkout). Reviewer: Claude Opus, which is a different lab from the author lane. Base worktree: z107.
ES is open, and nothing in the note claims otherwise. **No CLAIMED proof or disproof of ES.**

## 0. Verdict

**ACCEPT WITH FIXES.** I found no mathematical error in the parts I re-derived (§§1–2.2, §3's use of QR75, §5's limit
arguments, §6, the §7 citations and reductions). The MUST fixes below concern **priority and attribution**, plus one scope
sentence. The steering lemma §4 is new and is the main load-bearing piece. I followed each step and found no gap. However it
is long, compressed algebraic geometry, and Lang–Weil/Chebotarev/smooth-lifting bookkeeping was checked at the level of the
logic, not at full referee depth. Please keep §4 as "internal, one review" until a second reviewer reads it (§4 below).

| claim (COMPLEX) | verdict |
|---|---|
| (2) `E⇒N`, `F⇒M`, `M+N⇒F` over `B₀`; `B₀+E ⊢ M↔F` | **CORRECT.** Re-derived by hand, including both case identities and law (1) for every prime factor. Priority: see M1, M2 |
| §2.1 `K` + ES ⇒ a missing unit at primes `1 (4)`; strictness via the §3 models | **CORRECT** (strictness rel. QR75) |
| §2.2 genus-test identification; a GRH_q FP algorithm for the certificate | **CORRECT** (Bach = Jeřábek Thm 2.5, unconditional Linnik, finite-case existence via z81) |
| (3) `M⇏F`, `F⇏N`, `F+N⇏E` over `B` | **CORRECT rel. QR75 extension lemma.** Scope fix S1 is needed for `M⇏F` |
| §4 steering lemma (6) | **PLAUSIBLE / no gap found.** The step I would most want checked again is a second read of (a) |
| §5: ES at every infinite input; the `¬M(P,−1,2)` model; the `F+N` model | **CORRECT rel. §4 + QR75** |
| (4) `B+E⊬M` and `B+E+F+N⊬H` iff ES is true in ℕ | **CORRECT.** The "only if" direction is the bounded-witness argument |
| §6 Pell path `H`: EOL/PLS encoding, FP; `H` fails in the §5 models; the `IW₂` converse | **CORRECT.** The encoding was replayed (below) |
| §7 Jeřábek citations; the `N`-without-exit Turing reduction; guard removal (7) | **CORRECT.** Attribution fix M3 |
| §8 script and counts | **REPRODUCED** exactly, plus an independent replay |

Triage BARRIER-SCOPED with STATUS delta none: **agree.** This should be one FRONTIER §6 line, or a merge into the existing logic
line. Nothing here should go to STATUS.

## 1. MUST fixes

**M1 (priority: the §2 sign identity is classical).** The character computation behind both exits is Yamamoto (1965) and
Schinzel. It appears in Elsholtz–Tao, arXiv:1107.1010, **Prop. 1.6 with the proof in §4**: odd perfect squares have no
Type I/II solutions, shown by exactly this reciprocity computation. They use `ne+1≡0 (q)`, `e≡3 (4)`, and so on (repository
audit `sources/lit2026/audit-elsholtz-tao-1107.1010.txt`, lines 275–279 and 927–939). This already covers composite
(square) inputs, so it is more than the prime case. COMPLEX §2 credits only `HARDNESS_MAP.md` A2 and says it "extends the
prime extraction". *Correction:* add "the sign identity is Yamamoto's (ET Prop. 1.6, §4); new here is only the factor-exit
bookkeeping on arbitrary odd `n`, and its use as a fixed-call reduction over `B₀`."

**M2 (priority: (5) and `F⇒M` are Jeřábek's verbatim).** Map (5) is the function `f` in the proof of Jeřábek **Thm 3.5**
(`{0,1,2}×[1,(n−1)/2]→[1,n−1]`, `a₀=1,a₁=a,a₂=b`). The same-tag gcd and cross-tag ratio analysis is his as well. The
`F⇒M` direction is his **Lemma 3.2(i)**. §2 introduces (5) as "Equivalently the second oracle may be a collision for the
explicit map" with no citation at that point. It is cited only later in §7 as "the square-ratio collision idea".
*Correction:* cite Thm 3.5 and Lemma 3.2(i) at first use in §2. (I verified the numbering against the arXiv:1207.5220v3 HTML:
Def 3.1, Lemma 3.2, Thm 2.5 (Bach), Thms 3.4, 3.5, 3.8 (GRH_q equivalences), Lemma 3.11 and Thm 3.12 all match the note's
uses.)

**M3 (priority: Turing closure).** The class closure behind (7) is a known result, and its standard source is cited in the
very paper the note uses. Jeřábek Thm 2.1 is Buss–Johnson, `FP^PPA = PPA`. Buss–Johnson (APAL 2012) also treat PPAD/PPADS.
This attribution is **from memory and should be verified**; Turing closure of PLS is classical/folklore, also from memory.
§7's explicit splice compilation is fine as a self-contained check, but "general query-composition ideas are standard" should
name Buss–Johnson. *Correction:* cite them and present the splice as a convenience, not a contribution.

**M4 (scope sentence for `M⇏F`, both in §1 and §0's Result line).** Since `B₀ ⊢ M+N→F`, *every* model of `M∧¬F` must fail
`N`. In §3's second model the failure exists only because the primitive `J` is identically `+1` at `P` while the
squareclass group has order 2. That is, `J` differs from the first-order squareness test at `P`. This is said at the end of
§3, but the Theorem in §1 states `M⇏F` bare. A reader of only §0/§1 could take it to be a separation for an interpreted
Jacobi symbol. *Correction:* in (3) add "(`J` primitive; necessarily `¬N` there; with `J` = the squareness test at primes
this separation is unavailable, since then `M⇒F` at primes)". In contrast, `F⇏N` (first model, where every unit at `P` is a
square) has `J` equal to squareness and is the meaningful separation.

## 2. SHOULD

* **S1 (label hygiene).** The §0 label "PROVED (rel. z73–75 …)" hides the fact that the steering lemma §4 is new machinery
  that has never been reviewed. Write "PROVED (§§1–3, 6–7 rel. …); §§4–5 PROVED internally, one cross-lab review (this file)".
* **S2 (§4, positivity of labels).** "One positive representative `f` each" at the birth node presupposes that the order on
  each node field is fixed before marks. QR75 §4 does fix "each edge order and compatible real closures before marking", so
  this is fine. Say so in one clause, because the sign of `p=f/c` matters for `v=(p+u)/d>0`.
* **S3 (§4(a), the root edge at a vanishing pivot).** The tree schedules root tasks for *all* rational associates of a label,
  and the actual normalized pivot `f/(cl)` depends on the place `l` chosen in (a). Add one sentence explaining that associates
  absent from the prefix are handled by the tail rule (`q=f/(cl)` is an `l`-unit there, so `y` is integral from integral `x`).
  Associates `f/c′` inside the prefix vanish on the special locus and need no `y` condition at `l`; their `y` is integral
  anyway in the prefix presentation. I checked that both cases work, but the text leaves it implicit.
* **S4 (exposition).** The note is extremely compressed: §4 is roughly 2,000 words without displayed sub-lemmas. To be
  reviewable, split (a) into (a1) the existence of the number-field point on the smooth locus of `f=0`, and (a2) Hensel and
  generic lifting with `f≡l (l²)`.
* **S5.** The §2.1 certificate at the steered prime is trivial: with `u=1`, the triple `(vC,pvC,pC)` gives `t=v`,
  `d_ext=v+1`, `r=1`. It is worth one sentence that `K` itself, not the certificate, carries all the content there. This also
  shows concretely why §2.2's "missing-unit certificate discards the arithmetic".

## 3. Independent checks (both directions where finite)

* Author script replayed (`ulimit -v 900000`, under 1 s): output **byte-identical** to `data/z108/complex/check.txt`.
* Independent replay, `data/z108/xreview/REVIEW_COMPLEX_OPUS_replay.py` → `…_replay.txt`. This uses a different triple
  enumeration (loop `x≤y`, solve for `z`) and a Jacobi symbol computed by trial factorization plus Euler's criterion, with
  no reciprocity algorithm.
  * Every sorted triple at every `n≡1 (4)` with `5≤n≤1001` was decoded by my own code. In each case I checked the factor
    exit or the full §2.1 certificate: `d≡3 (4)`, `4t|d+n`, `(d,t)=1`, `r²≡−t (d)`, `t|x_min`, `t≤3n/4`, `d≤2n`, and
    `J(t,n)=−1`. I also checked that **no** certificate occurs at any square. At `n≤501` the counts are
    1,575 certificates (= author 1,057 + 518) and 13,327 factor exits, matching exactly. At `n≤1001` they are 4,292 and 46,222.
  * Law (1): 97,686 instances (`t≤40`, odd `d,n≤301`) pass. Weakening the modulus to `2t` gives 18,070 counterexamples, so
    the stated modulus `4t` is needed. This is the converse test.
  * (★): `(uvC,pvC,puC)` solves `4/p` for `p=dv−u`, `d≡−1 (4u)`, `u≤5`, `d<200`, `v<50`.
  * §6: for `3≤h<4000` the sinks of the forward graph are exactly the `H(h)` answers, there is exactly one, and `T`
    inverts `S` while strictly decreasing `x`. All Pell solutions with `x≤2000` lie on the `S`-orbit of `(1,0)`.
  * §2.2 existence: for every prime `p≡1 (4)` up to `2·10⁵` a first-side certificate exists, with least `d≤31`. This is
    EVIDENCE only, consistent with the z81 citation.
* Hand derivations: both case identities (`dgab=x(a+b)`, and `(4Z−1)gab=nZ(a+b)` → `dd′=n²+4ck²`); coprimality of
  `2ckn` with `d`; law (1) prime by prime (the `J(−1,r)` cancellation and the symmetry of `J(2,·)` under `±`); the collision
  analysis; `M+N⇒F`; the PPAD splice orientation; the PLS cost; the Pell unit argument after base change to `ℚ(√2)`, with
  the rank-four graded cone for spheres; and the regularity of the `P`-residue field when root tasks at `P` are skipped
  (a row with a vanishing pivot is still rational, and `q≢0 (P)` for nonassociate pivots).
* Model side (not finitely testable): consistency checks only. In model 1, (R) applied to `(q,P)` with square `P`-marks
  forces `χ_q(P)=0`, which matches reciprocity with `χ_P≡0`, and both supplements vanish since `P≡1 (8)`. In the steered
  models `P≡−1 (d)` at `d≡3 (4)`, so `P` is **not** a square at all marks. The QR75 §5 polynomial obstruction therefore
  correctly no longer applies, and the forced bit `χ_P(d)=1` agrees with the Hilbert symbol `(d,P)_d=(−1/d)`.

## 4. Coverage and dependencies not covered

* Covered: all of COMPLEX §§0–8 as text. §4 was covered at the level of logic: protection thresholds, content `c`, the
  Chebotarev disjointness `L∩ℚ(ζ_d)=ℚ`, geometric integrality of the generic fibre over `ℚ(f)` in (b), and why `u` varies
  on line labels.
* **Not independently re-verified (taken as given):** QR75 (`notes/z75/BCM4_QR.md`) extension lemma, purity, Hochschild–Serre
  and §§4–5; `BCM4_PUSH2` §5 Dirichlet lines; `IE1_ES` Thm 1 (`L(D)`); `LOGIC_LAGRANGE_PID` local lifting; z80 `IE1_SPLIT`
  (`IW₂` ⇒ `H`); z81 Thm B / Pollack; the z105 `U`→PLS remark. I read QR75 §§2–5 to confirm that the features COMPLEX uses
  are as stated: arbitrary vertical extensions, the take predicate, associates scheduled, and order fixed before marks.
* **ADD (`f648c888b`).** Per instruction, its separate independent fresh-prime/shift proof is to be reviewed separately and
  is **not** covered here. COMPLEX §4 does not cite ADD for any step, and I reviewed it as standalone. Both lanes are in the
  same wave, so there is no internal priority issue.
* Literature priority for "ES at every infinite input in an `IOpen`+PID model": I found no repository precedent (git grep).
  I did no external search beyond Jeřábek's paper, so treat novelty as internal only.
