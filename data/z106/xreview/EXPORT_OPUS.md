# z106 export — Opus scoped consistency review (final checkpoint)

**Verdict: ACCEPT. No required fixes.** Two optional wording refinements (O1–O2). The export may be applied as is, with
the R-line placeholder `Consistency audit pending.` replaced by `Consistency audit data/z106/xreview/EXPORT_OPUS.md.`

## Scope and pins
* Control file `.pi/side-agents/campaign-z86/z106-export.diff`, sha256
  `4c2d7f041d78f82a4e58dee7f07d343969bfd68857033cad230f16a320cd49b9` (verified).
* Math tip `419381f0af84011d2cf0dc358540bed616a23adb` (= my HEAD), including the five Opus reports in
  `data/z106/xreview/REVIEW_{PACKET,PACKET_R1B,BINOMIAL,BINOMIAL_R1B,BINOMIAL_FINAL}_OPUS.md` and the director's final edits
  (`419381f0a`).
* z105 base `1eaebc8e5`: ancestor of the tip. The masters at the tip are byte-identical to it: blobs FRONTIER `978f73f9f`,
  OPERATIONS `dce5c230b`, STATUS `aaf6513be` and WAVES `0213cbafe` match the diff's `index` lines.
  `git apply --check -p0` succeeds on the tip.
* This is a consistency review only. It is not a new math lane, and I did no long replays.

## Checks
1. **Notes vs export.** I read `notes/z106/PACKET.md` §§0–8 and `notes/z106/BINOMIAL.md` §§0–7 in full and compared each
   WAVES line and the FRONTIER sentence with the cited sections.
   * WAVES `+` 1, PACKET §§2,4: even `D≤p^.001`, `4D|p+k` and opposite signs hold, with balanced `x<1.3y`. `t=y/D` is
     squarefree with `Ω(t)≤4` rough primes. For `D≤exp(.001√log p)` §4 gives `(k/ℓ)=(−p/ℓ)` at every `ℓ|t`.
     Labels rel. GRH, Weil–Estermann, Mertens, sieve and Shiu agree with §0. ✓
   * WAVES `+` 2, §§6–7: there are ≤9 rough primes, and the two primes can come from different rows (§7, "the balanced rows
     need not be the same"). The new row has `x_i>p`. The exact labels at ℓ₁ and then ℓ₂ hold at `k₁,k₂`, and u remains
     unpaid. ✓ I re-derived the exponents: `Q∈[p^.384,p^(.399+o(1))]`, main term `p^.4089` against GRH error `p^.40395`;
     in §6, `L=H₀^.307`, error `p^.937475`, sieve parameter `(.29165−.096)/.09595≈2.04>2.03`. ✓ I checked `k₀=c²K`
     (pays neither ℓ, since `c≢±1`) and `k₁=b²K` (pays ℓ₁ only). ✓
   * WAVES `−` 3, §8: (4) gives `≤p^(.308+o(1))` against `≥p^.408` rows per K, so "almost all" is right. The old-prime
     Type II misses appear as a hypothesis, and "No exclusion at other y" matches §8's own scope. ✓ (See O1.)
   * WAVES `+` 4, BINOMIAL §§2,4–7: the (+)/(−) strips give (3)/(6). At k=103 there are twelve towers, with F and M not
     covering separately but jointly covering everything. The bound (12) is sharp under joint failure (§7). ✓
     **Independent replay:** I recomputed `ord₁₀₃2=51`, `|T|=12`, `|F|=36`, `|M|=49`, M missing exactly {2,49}={±2}, both
     in F, and `|F∪M|=51`. Phase 33 lies in M but not F, and it is absent from every single-tower set. This was a separate
     script, not the note's `joint()`.
   * WAVES `−` 5, §6: positive lower relative density misses every E≥G instance, rel. Brun–Titchmarsh and fixed-AP PNT.
     The EVIDENCE through `5·10⁸` comes from one C++ engine, as in the note. I did not replay it; REVIEW_BINOMIAL_R1B did.
     ✓
   * WAVES `→` and FRONTIER: "the third full residue is not forced" and "no universal payment or ES decision" match the
     checkpoints in PACKET §8 and BINOMIAL §7. No CLAIMED-level statement appears anywhere. ✓
2. **Triage and placement.**
   * PACKET is BARRIER-SCOPED. It is merged into the existing z99/z102-RECORD line of FRONTIER §6, which has the same
     record and label lineage. That line is in §6 (it follows line 1377). The sentence is tagged (z106) with its source. ✓
   * BINOMIAL is NULL and goes to WAVES only. ✓
   * Both STATUS deltas are none. STATUS changes only the wave header and `z86–106`, which corrects the stale `z86–104`. ✓
3. **Caps.** STATUS has 237 lines (≤250). The WAVES z106 entry has 7 lines plus its heading (≤12), placed newest first
   above z105. FRONTIER §6 keeps one line per dead end. ✓
4. **Review closure.** There are five reports, all from the other lab:
   * PACKET §§1–4: ACCEPT-WITH-FIXES. The F1 finite filter (`y≡2 mod 16`) is fixed in the note §3 and verified in R1B.
   * PACKET §§5–8: ACCEPT, with no required changes.
   * BINOMIAL R1: the failure-hypothesis wording is fixed, as REVIEW_BINOMIAL_R1B confirms.
   * BINOMIAL R1b and Final: correct, with no required changes.

   The R line's "finite filter and failure hypothesis corrected" is therefore accurate, and "Owed (z106): none owed for
   promoted math" is correct, since nothing new enters STATUS §1.
5. **User pause.** The OPERATIONS line
   `**User directive (2026-12-13 22:37 UTC): pause at the checkpoint, at or before 2026-12-14 00:25 UTC. No automatic continuation. Resume only on the user's explicit word.**`
   is unchanged and verbatim, and the campaign-status heading still says "through 2026-12-14 00:25 UTC". ✓

## Optional (O)
* **O1.** WAVES `−` line 3 is labelled "PROVED (`PACKET` §8, elementary)". Bound (4) is elementary, but "almost all
  constructed y" also uses the §7 supply `≥p^.408`, which is rel. Dirichlet GRH. Suggested wording: "elementary given the
  §7 supply". FRONTIER already carries the correct overall label.
* **O2.** In WAVES `+` line 4 one could add "for the two specified masks" after "asymptotically sharp", as in BINOMIAL §7.
  The current text is not wrong.

## Not checked
I did not replay:
* the C++ 500M adverse scan;
* the PACKET Python tables (§§3,5,8);
* the BINOMIAL §3 tables.

I did not independently re-derive the sieve constants beyond the exponent arithmetic above, and I did not check FRONTIER
outside the changed line.
