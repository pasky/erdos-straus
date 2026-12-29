# REVIEW_EXPORT_OPUS — independent hostile audit of the z132 master export

Reviewer: Claude Opus 5.5 (cross-lab; export authored by Astra). Pin: `cf9ef8672` (diff `471e59584..cf9ef8672` of
STATUS.md, WAVES.md, FRONTIER.md, OPERATIONS.md), source notes `notes/z132/*.md` §0s at the same pin, plus targeted
section reads (HUB §6, TAIL §6, CUT §4, PUSH §4, HINGE §§5–6, SMOOTH §1, QUADRATIC, KIT §7, OPEN, RIVER §6). Only `git show` and reading.

## Verdict: ACCEPT-WITH-FIXES

Nothing serious. There is no ES, almost-all or record claim. STATUS changes only its header and campaign line, consistent with every z132 §0 "STATUS delta: none" and
with the NULL / BARRIER-SCOPED triage. The labels in the changed FRONTIER §§6–7 and WAVES text match the notes on all the points I checked.
The fixes below concern proportionality and missing conditional inputs, not wrong claims.

## Required fixes (by location)

1. **FRONTIER §7 "Three strict moves", PUSH/SHOULDER sentence; WAVES z132 PUSH line (proportionality).** PUSH §0/§4 says
   the whole `m|5p+1, m≡11 (20)` branch is already ES-paid by z127 WILD §§2–2.1: all of it at p≡4 (5), and all but a
   relative-density-zero residual at p≡1 (5). The WILD identity does not depend on the size of m, so this also covers SHOULDER's range.
   Add this. WAVES now says only that "§§5–6's separate long towers" lie in ES coverage, which by contrast suggests the four-drop branch does not.
2. **FRONTIER §7 "Three strict moves", TAIL sentence; WAVES z132 RIVER/STAR/TAIL line (missing conditional inputs).**
   TAIL is conditional on THREE's stack **and** on TAIL's own sketched adaptations: §2 (MESH/MANY with a smaller bank), §3 (SIDESTEP/COVER at the new S) and §6 (9).
   Its §0 says "full independent review of the adaptations remains owed." Say so. Also say that `γ>4 log 2−2` needs the smaller first bank, so
   the first two moves change too. With THREE's original moves the threshold is `γ>.7806`.
3. **FRONTIER §7, "obtain its profiled (1) at θ=.134".** TAIL §6 needs `θ+B<.5`, i.e. `θ≤.215` profiled (`≤.145`
   unprofiled) at `t=1, δ=.0001`. The value .134 is what HUB §6 supplies, CONDITIONAL on its open one-sided correlation (5), not the
   requirement. Suggested text: "a profiled (1) with θ+B<.5 (e.g. HUB §6's θ=.134, CONDITIONAL on its (5))".
4. **FRONTIER §7 "Any fixed length".** Mark (MT) ⇒ conclusion as a sketch (SMOOTH §0: "sufficiency implications in §8 are
   sketches"). QUADRATIC's spacing handoff at `76a629a19` and its later edits are unaudited (QUADRATIC §0).
5. **WAVES z132 first bullet.** "HUB's second drop … use Dirichlet GRH and Hughes" reads as if HUB's first drop were GRH-free.
   HUB §§1–4 use GRH; only §5 adds Hughes/CORREL. Rephrase it as "HUB (GRH; Hughes only for §5's second drop)".
6. **FRONTIER §6 z132 line.** (a) FIVE §5's moving paid level is CONDITIONAL on Schinzel H. Say so explicitly, because the
   bullet header reads "PROVED rel. each §0". (b) For LAST, give the obstruction as §§5–7 and the component theorem as
   §§8–9, with §10 nonvacuity at sketch level, rather than "§§5–10" as one block.
7. **FRONTIER §7 HINGE.** Label the tuple as `(credit, minimum debt)` and state that both ratios are `>p^.002` (HINGE §5). Otherwise
   `(1,2rc)→…` is ambiguous.
8. **FRONTIER §7, dropped text.** The rewrite removed the only master-file pointer to `notes/z130/TWIST.md`, the
   inheritance result on BIT's *original* Ω. That is the one item stated on the original population and not on a new one. Restore
   one clause, or confirm that dropping it is intentional (WAVES z130 still has it). The dropped COSINE/HARMONIC varying-correction remark
   is adequately replaced by TAIL (10).

Optional: KIT §0 says its post-review edits to §§1, 5 and 6 (including "List limit") are unreviewed. FRONTIER could add
"(partly unreviewed)" to the KIT sentence.

## Spot checks that passed
* **HUB:** `H>4L^.47 b`, `b/c>L^.09/2`, `≥X L^−.13` distinct b, `X<b<2X`. "Keep TWO/DUAL" matches HUB's triage. The new population is correctly
  marked as not BIT's Ω.
* **CUT:** the dichotomy has a polylog diffuse branch (`4<H/b<17`, `b/c≍(log Y)^10`) and a concentrated branch via §1, from
  `≥exp((log Y)^8/4)`. Hughes is used only in the diffuse third lift. This is covered by the §7 preamble.
* **KIT:** §7 is CONDITIONAL also on Dedekind ERH, at the longer scale, in the banks case only. "Not a subset-product hit" and the high-order
  near-concentration caveat are supported (KIT §0, §7 tail).
* **RIVER:** `H>d>c>z>b`, so "only b a new low" is right. It is CONDITIONAL on INTERSECT (9) and SIDESTEP (4), not INTERSECT (1). §6 is
  elementary, BARRIER-SCOPED.
* **STAR, THREE:** INTERSECT (1) appears only for the THREE-stack items. THREE's "audited in parts, not end to end" is preserved.
* **SMOOTH (Q):** the range `q∈[X/Z, X L^−20000]` is `p^{.05+o(1)}`. Simultaneous progressions in c (mod M) and q (mod K) are as stated. The
  fixed-length terminal debt is `≍X`, consistent with ratios in `(2,8)`. QUADRATIC (A) is two-sided and (B) one-sided, and the extra-medium-prime
  obstruction is as stated. All are correctly marked open.
* **HINGE §6:** the equivalence and the parity rewrite are right. "bt even" with `A=gb²`, g squarefree, is equivalent to "t even or 4|A". Payment built on ★
  is stated, and no ES improvement is claimed.
* **EIGHTH §5:** `P^{73/75+o(1)}`, `hk′≤v`, none at full credit. FIVE/EIGHTH `y≫p^{1/8}` is sharp only under H.
* **FORCE, OPEN:** both are CONDITIONAL on (affine) Dickson. FORCE §4 is unconditional, with BV and no blanket Type II exclusion. OPEN excludes the 5p+1 case and higher ceilings.
* **LAST:** components of three triples with minima 2, 4, 8. ISLAND's isolation applies to the graph, not to transfers.
* **SEAM** (WAVES): forces credit, not retention.
* **WAVES R:** 18 notes (14 lanes + 4 director notes) and 97 review files at the pin are consistent. The WAVES z132 entry is 10 lines, within the cap.
* **OPERATIONS:** the pause and authorization text and the z131 block are moved into a subsection correctly. No push or submission is implied.

## Scope and nonchecks
I checked only the changed master text against the note §0s and the targeted sections listed above. I did not reprove any input or note,
read any lane review report, run any computation, check priority or literature, or check line counts beyond inspection.
Other FRONTIER sections and the unchanged STATUS text were not reviewed. The "Export review pending" placeholder was ignored as instructed.
