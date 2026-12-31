# z136 export audit E, final limited check (Claude Opus 5.5, independent hostile, reading only)

Pin audited: `10908b19a`. Scope: `git diff 1f6484076..10908b19a -- STATUS.md FRONTIER.md WAVES.md` only. I checked it against SHELTER §0, §5 (the "Simultaneous finite costs" paragraphs) and §9 at that pin, and against the fix lists of export D (`REVIEW_EXPORT_OPUSD.md`) and the wording fixes in SHELTER K (F1), L and M (F6). Context for the diff: the earlier export audits A–D.

## Verdict: ACCEPT (no required fixes; optional nits only)

I found no serious problem. Nothing claims ES, an ES lower bound or an exceptional-set gain. The new bounds are upper bounds, labelled CONDITIONAL on BP, and marked ineffective.

**Export D fixes.** All three have been applied:
1. WAVES now reads "under BP’s empty-boundary (V)".
2. The §8 extension is now its own "+" line, scoped to "odd n whose primes 3 mod 4 all exceed an ineffective `C(ε)`".
3. STATUS now adds "(cutoff not uniform as ε→0 …)".

**STATUS §1B, new §9 sentence.** It matches SHELTER §9 Theorem and the §0 Supplement for §9.
- **Count.** The count is stated explicitly: `4|m`, `n<mX≤H`, `w≡−1 mod R`, `B(w)≤H`, `rad B(w)|Z`. It cannot be misread as §7's `B(w)|Z³`, which was M F6.
- **Uniformity.** "Uniformly for all odd n" matches §9 ("uniformly for every odd n").
- **Sharpness.** "Sharp in exponent for each fixed odd multiple of 3 (unconditional lower bound, §6, m=4)" matches §6, which covers every fixed multiple of 3, and §6's words satisfy `rad B(w)|Z`.
- **Label and scope.** "Ineffective" is present, and BP is credited with "no priority claim". The row's preceding H^ε sentences stay, so the hard-prime bound does not read as weakened.

**WAVES.**
- **§§7–9 line.** The count statement agrees with §9. "Unconditional" is attached to the §6 lower bound. "Dropping `4|m` allows `≫_n H^{1/10}`" is supported by §7 (odd m) and by §9's last-curve remark (`m=2n`). The "+" class is consistent with the RECORD triage in §0. The Astra-authored RECORD has the gate's other-lab reviews, Opus L and M.
- **§8 line.** It agrees with §8 and with export D fix 2.
- **R line.** "98 specialist reports" equals 102 xreview files at the pin less the 4 export audits (file count only). The D entry is correct.
- **Caps.** The z136 entry has exactly 12 lines, which is at the cap. STATUS has 250 lines, also at the cap.

**FRONTIER B2.** The new sentences follow SHELTER §5 and K's suggested F1 text almost verbatim.
- X and Y are finite outside a fraction `O_δ(1/log log p)`, relative to GRH. On X, `g=p` already works elementarily at negative labels, so the GRH claim is conservative.
- S is finite iff `(p/R)=−1`. That criterion is elementary; the density ½ is GRH. This is right, and these finiteness claims correctly carry no BP label.
- "Finite root product need not mean payment" is the not-payment caveat K asked for.
- The deleted "no such supply asserted on Y" is properly superseded.
- "Outside a fraction … of the prime labels" means all prime labels in the dyad, as K reads it ("there").

## Optional nits (no action required)
1. **FRONTIER B2.** The sentence "the minimum root product … lies in `(T^{1−η},T^{1+η}]`" was unchanged in this diff. Its lower side is BP-conditional, but its label sits only in the parenthetical that closes just before it. Optionally, prefix the sentence with "Under BP,".
2. **FRONTIER B2.** Optionally, add a pointer after "does not extend to all odd n": "(sharp conditional `H^{1/12+ε}` at all odd n with `4|m`: SHELTER §9; STATUS §1B)".
3. **STATUS §1B.** The "All numerators" item is one physical line of about 2.2k characters. It is formally within the 6-line cap, but it is dense. Compress it at the next export.

## Scope and nonchecks
Reading only. I ran no computation and did no web search. I did not check:
- the proofs in §§5, 8 and 9, which reviews D, I–M cover, or BP's proof;
- unchanged text outside the diff, `OPERATIONS.md`, or the 42766c8a3..1f6484076 range, which earlier exports cover;
- the contents of review files beyond the extracts cited.

The "Export review pending" text was ignored as instructed.
