# z99 export consistency audit (Claude Opus, cross-lab)

Scope: consistency only. I audited `/tmp/eslit99/export-preview.diff` (sha256 `d8662c55…f7f007141`, verified) against base
`c10f70b95`. Sources: `es-z99-lit` at `55d81981a`, plus its uncommitted `DESCENT.md` wording fixes, `data/z99/xreview/*`, and
the cited old notes (`POWER_LADDER_ES` §5, `UNIT_ORBIT_ES` Thm 5.2, `BALANCED_LATTICE` Thms 4.1–4.2, `z91/HEIGHT` §§2,4).
I originated no research and launched no engines. I only read the `/tmp/opus_{short,long}.log` tails: HITS=0 for i≤5 and 0
survivors for L=17..39, which agrees with the author engines. No auth, provider or quota error occurred.

**Verdict: CONSISTENT. Export after B1 and B2.** No ES claim was found, and none is implied. Every promoted scope matches its
source or is narrower.

## Blocking (must change before the export commit)
* **B1 — the DESCENT review count.** Only **one** DESCENT review is committed (`REVIEW_DESCENT_OPUS.md`, ACCEPT; it says "a
  second reviewer is doing independent re-implementations"). So WAVES `R`'s "two each on ENDPOINT and DESCENT" is true only
  once the z99-walkcheck report has landed. If the report has not landed, write "one (+ walkcheck pending)". The one existing
  cross-lab review already meets the RECORD gate, so the promotion itself is not blocked.
* **B2 — the `DESCENT.md` header (note-side, not a master).** At `55d81981a` and in the working tree, §0 still says
  "Review: pending" and "independent check pending", and §4 says "replay coverage to be updated". The masters already call
  it reviewed and CERTIFIED with Opus checks. Fill §0 and §4 in the same commit (review R3 asks for this). State the
  coverage precisely:
  * the long engine was independently re-implemented (exact K, L=17..39);
  * the short engine was replayed byte-identically and its code audited;
  * the independent brute-force stop enumeration covers T≤25 only;
  * all stops were reversed exactly.

  Walkcheck covers the rest.

## Non-blocking (wording)
1. **STATUS §2 item 5 and WAVES z99 `+`1: "K as in §1".** In STATUS this reads as STATUS §1. Write "K as in `ENDPOINT.md`
   §1".
2. **FRONTIER "Caps, not ES" line (≈1346).** The relabel is sound. The source is `BALANCED_LATTICE` Thms 4.1/4.2, which need
   Dirichlet GRH plus Dedekind zeta of ℚ(ζ_{lcm(8P,ℓ)},√p,S^{1/ℓ}). Both are covered by the Lean-checked statements, and
   `REVIEW_LIT_UPDATE_OPUS` §3 endorses the relabel. However, `LIT_UPDATE` §1 names only `CAP_INTERPOLATION` Thm 4.2, not
   `BALANCED_LATTICE`. Cite `BALANCED_LATTICE` Thms 4.1–4.2 in the line, so that the pointer actually supports the claim.
3. **The STATUS §3 z99 line and the WAVES `+`3 Schanuel line.** Add "(Schanuel whole-closure fresh replay still running at the
   snapshot)", as `LIT_UPDATE` §1 says. Calling all three checks done overstates that one slightly.
4. **FRONTIER banner: "ES remains open in this review."** The phrase is vague. Prefer "ES remains open: no accepted proof as
   of the 2026-12-13 snapshot (`notes/z99/LIT_UPDATE.md` §7 for search limits)".
5. **Historical wave blocks.**
   * The z80 block (≈2779) is rewritten to depth 39. The attribution is clear.
   * The z78 block keeps its historical "depth 11" but gains a supersession pointer.

   Both are acceptable, but the policy is mixed. Either leave the z80 block at 16 and add "(extended to 39 in z99, §7
   item 9)", or keep it as drafted. Not required.
6. **"positive rational nonsquare endpoint".** `ENDPOINT` proves the result for x=q/p≠1, r∤pq, in a nonsquare cell; it notes
   that nonsquareness is not used by the inequality. The master wording is narrower than the theorem, so it is safe. Optional:
   "q/p≠1, nonsquare cell".

## Checked and consistent
* **ENDPOINT.**
  * `V≤(10000rpqK)^600` and the K definition match §1.
  * `RationalEndpoint.lean` scope is "two integer closing steps", as in §1.
  * It is labelled PROVED rel. explicit integer abc (Lean-checked by Sutherland, unrefereed). The triage is TARGET, placed in
    STATUS §2.
  * There are two Opus reviews. The old abc-conditional `de≤N^θ` clause is replaced at every master occurrence: STATUS §2.5,
    FRONTIER §6 (≈1501), §7 item 9 and the z78 block. No stale quotation remains (grep of "abc", "N^θ" and "θ < 1/4").
* **DESCENT.** It has P depth 39 with Q at odd level 39 unchanged, the per-depth `exp(O(√L))` search without abc, and the
  "not all-depth" caveat (`R17_PUSH` §2). Every current-scope "depth 16" is updated (STATUS, FRONTIER §§5, 7.9, OPERATIONS).
* **ERH relabels.**
  * `UNIT_ORBIT` Thm 5.2 and `POWER_LADDER` §5 need only Dedekind zeta functions of explicit Kummer fields, and the M2 Artin
    entry likewise.
  * "checked for all **prime** q≤10⁶" corrects the old "all q" (the source covers primes).
  * "all odd primes q rel. Lenstra + ERH" matches Definition 5.0, since q≡1 (12) primes are nonsquares.
  * Artin holomorphy and general Hecke/automorphic GRH are correctly not claimed. EQ and S are retained.
* **The abc relabel of z91 `HEIGHT`.** It uses ordinary integer abc on fixed marks (ClassicalABC). The ineffective "no evaluated
  onset" is retained, and the scope (not all levels, not the least seed) is unchanged.
* **RECORDS.**
  * §3: "arbitrarily many" is the source's `≫log₃p` drops below `c log p`. The inputs (WILD §4 construction, ET 1.9, z80,
    Linnik, fixed-AP PNT) match, with no abc and no Dickson.
  * §2: the CERTIFIED table matches.
  * §4: 506,923 primes, 300M, EVIDENCE, 12289 with Q coprime to all paid E.
  * The triage is METHOD-CX, recorded as one FRONTIER §6 line, with no STATUS row. This is correct.
* **Literature.**
  * Trybushnyi v2's `4≤K≤(log N)³/B` and Liu/Murakami scopes match `LIT_UPDATE` §2.
  * There are 3,214 index records (3215-line TSV) and 121 digests.
  * The z84 line now says "not by itself general Dedekind…".
* **Budgets.**
  * STATUS has 237 lines (≤250).
  * The WAVES z99 entry has 7 lines (≤12).
  * FRONTIER §6 gains one line, and no wave block was added at the top.
  * STATUS §2 still has 6 targets.
* **Labels and cross-lab.** The work is authored by Astra and every review is by Opus. "Owed (z99): none" holds once B1 and B2
  are fixed.
