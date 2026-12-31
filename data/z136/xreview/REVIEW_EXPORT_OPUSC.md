# z136 export audit C, addendum only (Claude Opus 5.5, independent hostile, reading only)

Pin audited: `b987dece1`. I read `git diff 0c5751906..b987dece1` of `STATUS.md`, `WAVES.md`, `FRONTIER.md` and `OPERATIONS.md` (OPERATIONS is unchanged). I checked it against the fix lists in `REVIEW_EXPORT_OPUS.md` (A) and `REVIEW_EXPORT_OPUSB.md` (B), against SHELTER §6, and against the §0 blocks of the newly quoted notes at that pin. I also checked SHELTER §6's last two paragraphs (the threshold among integer powers) against PRIORITY §1 (BP Cor. 1.4 as stated) and THROAT §1, application 3.

## Verdict: ACCEPT-WITH-FIXES (minor only)

I found no serious problem. Nothing claims ES, an ES lower bound or an exceptional-set gain.

**Fix lists.** Every required item of A (1–3) and of B (1–9) has been applied, and so have A's recommended minors. The new FRONTIER text matches the §0 of each source note:
- LIFT: "no disjoint pair except two units", on either label.
- SPRING: the actual-divisor exit on the same primes; the Dickson trap is on separate primes.
- COBRA: the enlarged word at `p=1074483481` is a CERTIFIED instance.
- ISOLATE: all three faces, one negative label.
- TWINE: `3v+2` is attainable.
- AGGREGATE, ODD and PINION (`≤p^δ` denominators).
- REACH, NETWORK (sampling rel. Dirichlet GRH), FOLD, LAND and BRANCH (Dickson) have been merged into the existing lines.
- The SHELTER §5 sentence now has `R≡3 (4)`, `R<p`, per-η exceptions `O(T^{1−η/2})`, and GRH nonvacuity on X,S only.

**Masters.** STATUS §1B now says "uniformly", "ineffective" and "no priority claim". WAVES now cites PRIORITY only for the THROAT §§1–4 route, and FOLD has moved to a "+" line. STATUS is 250 lines and the WAVES entry is 10 lines, both within cap.

**SHELTER §6 in the masters.** The masters label the negative side PROVED elementary and put the `B(w)|Z²` side under BP, as SHELTER §6 does. Both scopes are correct:
- FRONTIER: no-cap fails at `n=9, m=4, B(w)|Z³`; not a counterexample for `Z²`.
- WAVES: "−" line.

**Threshold paragraphs.** They are supported for j=1,2:
- `uv|Z²` and `Z|nX` give heights `H^{O(1)}`.
- `YW` is integral.
- Away from n, `v|Z²|XZ`, so XY and XW are integral outside `S={l|n}`, also after scaling by `m/n`.
- S has weight `≤log H`, within PRIORITY §1's uniform-S Deduction, case M.
- Decoding costs only the divisor bound.

PRIORITY §1.3 itself states that the decoder is THROAT's and not BP's, so the attribution is correct. The negative side for `j≥3` (with `B(w)≤H`, `m=4`, `n=9≡1 (4)`, count `≫H^{1/12}`) follows from the §6 construction (`B(w)≤(ah)³≪t¹²`).

## Fixes (minor)
1. **SHELTER §6, threshold paragraph, "for `j≥3` no such bound holds".** As written this can be read as failure at every n. At `n=p≡1 (4)`, and at odd n whose prime factors are all 1 mod 4, THROAT Theorem B and SHELTER §3 give `≪H^ε` with `B(w)≤H` for every j, because `rad B(w)|Z` suffices there. Say instead that the bound is not uniform over n and fails at each fixed odd multiple of 3 (for example `n=9`), uniformly for `3|n≤H^{1/3}`.
2. **SHELTER §0, Supplement line.** Write "via PRIORITY §1 case M and THROAT §1 application 3". At present it names PRIORITY only, but PRIORITY §1.3 disclaims the decoder.
3. **FRONTIER §6, "Doubled words", FOLD.** Add "at `p≡1 (8)`", following FOLD §0.
4. *Optional:* the FRONTIER B2 sentence on SHELTER §6 could add that the `B(w)|Z²` bound at all n is CONDITIONAL on BP. At present only WAVES says so.

## Scope and nonchecks
Reading only. I ran no computation and did no web search. I did not check the following:
- the §6 polynomial identities (review F covers them), or other unchanged text;
- BP's proof, Vojta, PRIORITY's geometric threshold checks, or THROAT's proofs beyond the interface;
- note bodies beyond §0, except targeted greps (SHELTER §5, FOLD §5 and the Gap, COBRA §1, NETWORK);
- the 91-report count, or the push and quota state.

The "Addendum review pending" and "Export review pending" lines were ignored as instructed.
