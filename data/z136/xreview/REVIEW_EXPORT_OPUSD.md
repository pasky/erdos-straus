# z136 export audit D, final limited check (Claude Opus 5.5, independent hostile, reading only)

Pin audited: `1f6484076`. Scope: `git diff b987dece1..1f6484076 -- STATUS.md FRONTIER.md WAVES.md` only. I checked it against SHELTER §0 and §§6–8 at that pin, and against the fix list of export C (`REVIEW_EXPORT_OPUSC.md`). I also used PRIORITY §0/§1 and THROAT §0 for the meaning of "(V)".

## Verdict: ACCEPT-WITH-FIXES (minor only)

I found no serious problem. Nothing claims ES, an ES lower bound or an exceptional-set gain.

**Export C fixes.** All four have been applied:
1. SHELTER §6 now says "for `j≥3` this fails for multiples of 3 such as n=9".
2. SHELTER §0 now cites "PRIORITY §1 case M and THROAT §1 application 3".
3. FRONTIER §6 FOLD now has "at `p≡1 (8)`".
4. The FRONTIER B2 sentence now puts `B(w)|Z²` at all n under BP via PRIORITY §1 and THROAT §1, as SHELTER §6's threshold paragraph does for j=1,2.

**STATUS §1B, new sentence.** It is supported by SHELTER §8 and its §0 Supplement.
- **Cutoff versus fixed n.** The order of quantifiers is right: for each ε there is a cutoff `C(ε)`, and the extension covers odd n whose primes 3 mod 4 all exceed it. This matches §8 ("no single cutoff has been proved to work for every ε"). Arbitrary powers are allowed and small primes 1 mod 4 need not be excluded, both as in §8's last paragraph. "Uniformly" is supported by BP p. 3 together with rigidity giving one finite list. "Ineffective" is carried by the row.
- **Scope.** `4|m` is retained. "Fails at n=3 by §6" is right: the §6 words have `B(w)≤H` and `B(w)|Z³`, so `rad B(w)|Z`, and 3 lies below any cutoff.
- **Label and credit.** The sentence is labelled CONDITIONAL on BP Thm 1.3, under BP's empty-boundary input, and credits BP.

**WAVES §§7–8 line.**
- **Cubic cap.** The bound `≪H^{1/12+ε}` holds uniformly in odd n under `4|m`, `B(w)≤H`, `B(w)|Z³` (§7 Theorem plus §8 "Uniform cubic count"). It is sharp for fixed `3|n` (§6, m=4).
- **Odd m.** `≫_n H^{1/10}` with odd m matches §7's "Why `4|m` matters": `m₀=z²−z+3` is odd, as is `m=n`.

**Caps.** STATUS is at its 250-line cap. The z136 WAVES entry has 11 lines. The "95 specialist reports" count is consistent with 98 xreview files less the A, B and C export audits (file count only).

## Fixes (minor)
1. **WAVES, `SHELTER.md` §§7–8 line, "under (V)".** This is ambiguous. In THROAT, "(V)" means rational-point *truncated* Vojta, which is the Hu route; BP's (V) is the empty-boundary inequality (PRIORITY §0). Write "under BP's empty-boundary (V)", or "under BP's Vojta input".
2. **Same line, "§8 also extends the two upper counts of STATUS §1B".** Add the scope: "to odd n whose primes 3 mod 4 all exceed an ineffective `C(ε)`". This is a RECORD-type extension per SHELTER §0 (Supplement §8), but it sits on a "−" line. Either split it onto a "+" line (12 lines, still within the cap) or keep the qualifier explicit.
3. *Optional,* STATUS: after `C(ε)`, add "(cutoff not uniform as ε→0; no fixed-n claim for all ε)". This is already implied, but it would prevent a fixed-n misreading at, say, n=7.

## Scope and nonchecks
Reading only. I ran no computation and did no web search. I did not check:
- the proofs in §§7–8 (degree lemma, rigidity, BP's covering), which reviews G–J cover, or BP's proof;
- unchanged text outside the diff, or `OPERATIONS.md`;
- the contents of the review files beyond the file count.

The "Export review pending" text was ignored as instructed.
