# z97 export consistency audit (Opus, scoped)

* **Assigned:** the immutable diff `.pi/side-agents/campaign-z86/z97-export.diff` in the main checkout
  (sha256 `78add126…08517`) against base `2ddc1fefde5c0939a253125871c005e0f7bbbf9e` (this worktree's HEAD).
  `git apply --check -p0` succeeds on that base.
* **Scope (per assignment):** consistency only — the changed headers, and the WAVES z97 claims against
  `notes/z97/{LOWER,RECIPROCITY}.md` and their ten reports in `data/z97/xreview/`. **No full math re-review.** Both notes
  are triaged NULL with STATUS delta none, so no promotion is involved. The `R` line text "Export consistency pending" is
  left to the director.
* **Reviewer:** Claude Opus. Authorship of z97: Astra (all ten reports say "cross-lab for Astra").

## Verdict: CONSISTENT — one recommended wording fix (non-blocking), a few optional points

### 1. Headers and pointers (all OK)
* STATUS line 3 `z96 → z97 (2026-12-13 UTC)`: the z97 note and review commits are all dated 2026-12-13 ✓. "ES open
  (`WAVES.md`, z86–97)" ✓. STATUS §1/§2 are unchanged, matching NULL/none in both §0 blocks ✓. STATUS is 237 lines (cap 250) ✓.
* FRONTIER header `through z97`, with no z97 inline text. This matches the z94/z95 precedent (header bumped, no content) and
  NULL triage (AGENTS §3: NULL goes only to WAVES). Several RECIPROCITY reviewers said "at most a FRONTIER §6 one-liner"
  as an *option*; leaving it out is consistent with the note's own triage ✓.
* OPERATIONS "Owed (z97): none owed for promoted math": nothing was promoted, and every review owed on the reviewed
  sections is on file (§3 below) ✓.
* The WAVES z97 entry is 6 lines excluding the heading (cap 12) and uses the four-part format ✓.

### 2. WAVES z97 claims vs the notes
| WAVES claim | source | check |
|---|---|---|
| `+` LOWER §§2–4: at every sufficiently large hard p, each signed shell of (3) has `≫_b B log³p` **distinct ordered inverse pairs**, `B=⌊p^b⌋`, `2/3<b<1`; nonzero errors | §4 Corollary (3) plus the §4.1 strengthening (squarefree h ⇒ distinct pairs, "same label, plus elementary divisor bound"); `B/2<|r|≤B` | ✓ The quantifiers, range of b, per-sign statement and label (rel. §0 inputs: Weil/Salié/Beurling–Selberg/Kusmin–Landau/divisor) all match. |
| `+` LOWER §11 elementary: J, U and grouped signed comparison together detect full Type II; no sign bound | Theorem G, (12)–(13): "J or U or (13) is equivalent to full Type II" (p≥17, p≡1 mod 4); §11.3 "I cannot control its sign" | ✓ Optional: "central atom" is §§2–10 vocabulary. §11 lacks a lower bound for the signed dual (14)/(15) under joint J,U failure, so "no lower bound for the signed dual under joint J,U failure" would be more exact. |
| `+` RECIPROCITY §§3,6,9 (supply rel. Lean-checked Dirichlet GRH + linear sieve; unrefereed, not formalized): sign-variation test pays with sufficient reserves; full generation available; log-power clusters with three negative prime marks per row | §3 Theorem (`H_0>0`, `c≤b` ⇒ actual Type II; elementary); §6 Theorem (a single generator at `≫T/(R log²T)` levels in three bands, hard p, with the 11/19 elementary exit); §9 Theorem (two marked negative primes plus a forced third, `T=(log p)^64`) | ✓ Labels match §0. Optional: "full generation is available" could add "at `≫T/(R log²T)` levels per band". |
| `−` RECIPROCITY §§7,10: enlarged reserve boxes miss at almost all supplied power-band levels; the §9 cluster can be chosen to require a large cofactor split at every completion; rare winners not excluded | §7 Theorem (`√p`, `p^{3/4}` bands only, radii `48b`, `⌊p^.014⌋`, exceptions `o(T/(R log²T))`, w=0 included); §10 split theorem (exceptions `o(T/(R log⁴T))`); §7 Scope / §10 "where it stops" | ✓ "Power-band", "almost all" and "rare winning levels" are scoped correctly. **Recommended fix (R1):** §10 is necessary only for completions of `4/p` **after `1/X`** (fixed first denominator X), as §0 R1c says. "at every completion" alone could be read as every ES solution. Change to "at every completion after `1/X`". |
| `−` LOWER §13 elementary: (19) bounds primes with simultaneous J,U failure **and** a successful nonunit small-defect winding, not all failures | §13: `≪_ε X^{8/9+ε}K^{4/3}`, primitive (17), `a>1`, `2≤k≤K`; unit escape (a=1, including s≤−2 after 2ddc1fe) | ✓ "Nonunit" = `a>1`, "small-defect" = `k≤K` — exact. |
| Assessment RECIPROCITY §§12–16: variable-endpoint interval can pay the last rounding but is not forced | §13 width theorem PROVED; §14–15 PROVED formulas/spacing; §16 sufficient rule PROVED with examples (47737, 𝔐 family rel. Dirichlet); necessary hurdle fails at 241/409/2521/3361 (EVIDENCE) | ✓ As a synthesis "Assessment" is conservative, not an overstatement. Optional: the PROVED R2a width result (Type I with p in the middle slot, `h≫p/log p`) is not mentioned. Leaving it out is allowed NULL compression. |
| `→` no pointwise lower bound, no target change, ES open | both §0 Scopes | ✓ |
| `R` ten Opus hostile reports on Astra work | `data/z97/xreview/REVIEW_*` | ✓ exactly 10 (LOWER: base, R1B, R1C, R2, R2B; RECIPROCITY: base, R1B, R1C, R2, R2B) |

Omissions allowed under NULL compression (optional, not required): LOWER §§7–10 (central-atom isolation), and the LOWER §14
Type I first-crossing falsifier, which is in LOWER §0 Result but not in WAVES.

### 3. Review chain vs §0 Review lines
* LOWER: the reviewed commits `c6105601a`, `b0074bf06`, `b6b20645d`, `b4471860f`, `694bdc64d` and the report commits
  `bcafbda32`, `713d1fff4`, `d8d317007`, `27093e258`, `f1f29b76a` all match the reports' own assigned ranges/commits ✓.
  All are ACCEPT. The R1C F1 frequency fix was verified in R2 §1. R2B had no required fixes, and its optional O-a (a=1,
  s≤−2) was applied in `2ddc1fe` ✓.
* RECIPROCITY: the ranges `9d89beb1d`, `…7188c366b`, `…e5c8e3fe3`, `…26aca4d97`, `…39ba608c2` match the reports. R1–R3 were
  verified fixed in R1B, S1 in R1C, M1 in R2B. The R2B cosmetic "R2b none; R2b none" was fixed in `2ddc1fe` ✓.
* Post-review changes: the only note commit after the last reviewed commits is `2ddc1fe`. It edits only Review lines,
  applies O-a, and relabels the LOWER §14 two-example replay as CERTIFIED. The relabel is justified by R2B §4 (independent
  replay).

### 4. Replays (bounded, `ulimit -v 6000000`)
* I ran the LOWER §14 snippet verbatim (<1 s). The output matches the note: 3361 minimum F=17 at k=182 (S mod F=7); q-lists
  {3,15}, {11}, {3,39,163,2119}; repair S=74103≡0 mod 17; 2521 minimum (19,460,1171) with q∈{7,1099}, both S≡17 mod 19.
* The exact `Fraction` check of `4/3361 = 1/990+1/5555+1/336066390` returns true.

### 5. Not checked
No mathematical re-review of any proof (by assignment); I did not replay the census scripts `z97_lower*.py` or
`z97_reciprocity*.py`; no priority check; and I did not check STATUS/FRONTIER passages that the diff does not touch.
