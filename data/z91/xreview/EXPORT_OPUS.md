# z91 export consistency audit (Opus, cross-lab, independent)

**Base:** `aef85819e` (branch `side-agent/es-director`). **Object:** the untracked, immutable proposal
`.pi/side-agents/campaign-z86/z91-export.diff` (72 lines, changes to STATUS, WAVES, FRONTIER and OPERATIONS). I compared it
against the HEAD versions of `notes/z91/{AMPLIFY,HEIGHT,FRESH}.md` and all 15 reports in `data/z91/xreview/REVIEW_*`. I did
not apply the proposal or edit any master file. This is a consistency and scope audit, not a new full mathematical review.

**Verdict: ACCEPT WITH FIXES.** There is no headline, no STATUS promotion and no ES claim. The single STATUS change
("Waves z87–91 changed no headline result") is correct. All required fixes from the 15 lane reviews are applied in the
notes. Three small required wording or bookkeeping fixes are needed before applying the proposal (R-1 to R-3). There are also two
"should" items (S-1, S-2), one of which is a merge recommended by a reviewer and dropped without comment.

## 1. Required changes (before apply)

* **R-1 (FRONTIER §6 line, scope of the lead clause).** "Silent signed square rays need not have a squarefree deficit" is
  stated without a label. Only the *existence* of many silent rays is PROVED (HEIGHT §4). The absence of a deficit on them
  is CONDITIONAL on abc (§2 Theorem). The reviewer's suggested line (REVIEW_HEIGHT_OPUS §6) carries "under abc" in its
  lead. Suggested replacement: "Silent signed square rays exist in bulk and, CONDITIONAL on abc, need not have a
  squarefree deficit: PROVED rel. PNT …". The rest of the line is accurate:
  * ⌊X^.04⌋ selected seeds (one of each pair ℓ, 33ℓ);
  * relative density one in p≡1 (840), (11/p)=−1;
  * e≤p^.16, so H=p^.4 satisfies eH²<p and p^η≤H as the Theorem requires;
  * "not all levels or the least seed" matches the §4 Limit.
* **R-2 (WAVES AMPLIFY first `+` line, inputs).** The line cites "§§1–8" with inputs "Dirichlet, exponential sums, PNT,
  sieve and ET Prop. 1.7". However, §8 "Nonvacuous size and signs" (prime packets) is PROVED only relative to the
  Lean-checked Dirichlet GRH (Alpöge; unrefereed), as AMPLIFY §0 says. The line's actual claims come from §3, §§5–7 and the
  ET budget. Change the pointer to "§§1–7" (optionally "and §8 budget"), or append "(§8 prime packets rel. Dirichlet GRH,
  Lean-checked, unrefereed)".
* **R-3 (WAVES R line, bookkeeping).** Replace "Export consistency pending." with a pointer to this report and its verdict
  (`data/z91/xreview/EXPORT_OPUS.md`, ACCEPT WITH FIXES, applied). If S-2 is not done, add a clause saying so.

## 2. Should (recommended)

* **S-1 (WAVES HEIGHT `−` line, labels too weak).** The label "§§12–16 (Assessment)" covers results that are proven or conditional:
  * §§12–13 are PROVED (Mertens, PNT, Bertrand). The stall amplification, "repeated valuations would penalize a high stall", is a theorem.
  * §14 is PROVED rel. Burgess. At every large p, Z=p−2ℓ violates the lock yet misses all X and static prices for b≤ℓ².
    Here Z need not be prime.
  * §15 is PROVED (elementary).
  * §16 is CONDITIONAL on Schinzel H and Dirichlet. This is the prime link.

  Suggested wording: "PROVED (§§12–15, rel. Mertens/PNT/Bertrand, Burgess in §14): … ; CONDITIONAL on Schinzel H (§16): …".
  Also, "for any fixed multiplier range" understates §16, where L is any finite range chosen *after* ℓ. This is optional.
* **S-2 (FRONTIER merge dropped without comment).** REVIEW_HEIGHT_R2 §§5,7 recommended merging the Eleven lists, at export, as a
  one-clause refinement of the FRONTIER WORD_SIGN "Words" line (currently FRONTIER l. 2803). REVIEW_HEIGHT_R2B §1 called
  this "an orchestrator task". The content of that clause: the full windows thin the outer cores at p≡2,6 (11) to a
  singleton {2}/{6}, and the middle cores to {2,6}; HEIGHT §10. The proposal omits the merge. Either add the clause or
  record the deliberate omission in the R line. In either case the cascade stays a WAVES `+` item, which matches the
  review.

## 3. Optional

* O-1. The AMPLIFY §§20–21 line correctly says "asymptotically". The reader could also be told:
  * the rate is ineffective, and the reviewer measured LP/d between 0.56 and 1.04 up to 2·10⁴;
  * at 409 the prime scales already exceed the dimension (105 vs 102), which forces a hit, consistent with ES(409).

  I replayed the §21 snippet and got 409: 105/102 and 2521: 365/630.
* O-2. FRESH is labelled NULL in its note (forms PROVED and known in substance, replays CERTIFIED as scoped), while WAVES
  calls it "Assessment". This is harmless; "NULL (Assessment)" would match the note exactly.
* O-3. HEIGHT §0 says "Triage: NULL", yet a FRONTIER §6 METHOD-CX line is exported from §4. The REVIEW_HEIGHT_OPUS §6
  endorsement makes this legitimate. A lane-side §0 note "METHOD-CX line exported" would remove the mismatch. The R1b
  equal-ratio point (REVIEW_HEIGHT_R1B §6) could be absorbed into the same line, which is also optional.
* O-4. Placement in FRONTIER §6, next to the z90 line inside the z81 block, follows the z90 precedent. §6 is not
  chronologically ordered.

## 4. Claim-by-claim check of the proposal

| Proposal item | Source | Finding |
|---|---|---|
| STATUS header z91; "z87–91 changed no headline", "z86–91" | all §0: Triage NULL, STATUS delta none | correct; STATUS stays at 235 lines |
| FRONTIER header "through z91" | — | correct |
| FRONTIER §6 silent rays | HEIGHT §§2,4; REVIEW_HEIGHT_OPUS §§3–4,6 | correct apart from R-1 |
| WAVES AMPLIFY §§1–8 (two-sided transport; ≥p^.98 inputs; bounded mixed escapes; nonmixed exclusions via Thm 2.2 / I1; ET control p^{3/5+o(1)}) | §3 (Dirichlet), §5 attribution (R1 applied), §6 unconditional mixed bound, §7 p≡1 (8) | correct apart from R-2; "not a smaller exception" matches the Scope |
| WAVES AMPLIFY §§11–19 (contraction, repeated deficits, coset rigidity, Bernoulli–Lucas trace ≠ positivity; 3361 EVIDENCE with Opus replay) | §§11–12, 15, 17; REVIEW_AMPLIFY_R2C (independent 3361 replay) | correct; the R1C-R2 requirement on any §10 mention is vacuous because §10 is not mentioned |
| WAVES HEIGHT §10 cascade, 5/11 | HEIGHT §10; REVIEW_HEIGHT_R2 §3 | correct, see §5 |
| WAVES HEIGHT §§1–4 and §§12–16 | HEIGHT §§2,4,12–16; R2B/R2C reviews (99961 independently replayed, R2C §5) | correct apart from the weak labels in S-1 |
| WAVES AMPLIFY §§20–21 o(p) rank packing | §21 theorem (p≡1 (8), sup over (21) = o(p)); asymptotic paragraph added in aef85819e (S8) | correct |
| WAVES FRESH | FRESH §§1–3, NULL | correct (O-2) |
| `→` no propagation, no ES implication | all Scopes | correct |
| R line: 7 + 6 Opus, 2 Astra | file inventory: 7 AMPLIFY, 6 HEIGHT, 2 FRESH | the counts are correct; R-3 applies |
| OPERATIONS "Owed (z91): none owed for promoted math" | nothing is promoted to STATUS; every lane is cross-lab reviewed (Astra lanes by Opus, Opus FRESH by Astra) | correct |
| WAVES cap | 7 lines, two `−` lines | within the 12-line cap and the "one or two lines" for `−` |

## 5. The HEIGHT 5/11 cascade (focus item)

The proposal text matches HEIGHT §10 "Cascade" exactly as scoped:
* p≡2 or 6 (11);
* K=(p+11)/12=rA, with r the unique inert occurrence (order 10 mod 11) and A split completely in ℚ(ζ₁₁);
* 11 divides J=(5p+1)/6 when p≡2, and F=(p+5)/6 when p≡6. The proposal's "respectively" order is right: 5·2+1≡0 and 6+5≡0 mod 11;
* Five then forces complete splitting in ℚ(ζ₅) on that budget.

The inputs are right: the negative-word decoder (DEDEKIND_ES Thm 4.5) and reciprocity, plus the elementary Eleven lists.
The Dickson stress claim, "the four local tests can all miss together arbitrarily far out", is the §10 construction with
both branches. I checked the base rows with GNU `factor`:
* 2521≡2 (11): F=421, J=11·191, K=211≡2, T=2311.
* 12601≡6 (11): F=11·191, J=10501, K=1051≡6, T=11551.

Both J=11·191 and F=11·191 have all factors ≡1 (5), which is consistent. REVIEW_HEIGHT_R2 §3 replayed the cascade on 224 cases
up to 3·10⁶ with 0 mismatches and checked admissibility prime by prime. The omitted conclusion p≡1 (5) does not matter.

## 6. Applied reviews (all 15)

* **HEIGHT.** R1 (Theorem hypotheses generalized to p≡1 (8), e≡3 (8), (e,p)=1) is applied in §2. The R1c bookkeeping fix
  (Review line) is applied. R2-1 is applied: §11 cites LONGSHOT_PIGEONHOLE Prop 1.4 and CLASS_FORCING Lemma 4.1, and limits
  the novelty claim. R2c-1 is applied: §15 reads "jp=aN·s+(a+jN)". R1b and R2b had no required fixes.
* **AMPLIFY.** R1 is applied: the §5 "Attribution and scope" paragraph. R2 is applied in §0 and §10 (the sensitivity check
  under the unreduced-cost convention). S7 is applied: aef85819e restored the §0 summaries of §§11–13 and §§15–16. S8 is
  applied: the asymptotic-only paragraph after §20 cites the surviving shifts at 2017 and 6073. R2a, R2b, R2c and R3a had
  no required fixes.
* **FRESH.** Every required item from both Astra reports is present at HEAD:
  * R1c has the D>0 hypothesis and the counterexamples;
  * unordered certificates and the u≤p+1 cutoff are stated, and the unified certificate starts above 5;
  * §2 has been reduced to the Q₀ sentence and scoped nulls;
  * R1d is credited to redteam-automorphic-2 Lemma 2.1, and the mean and genus claims are deleted;
  * R1b states its map and coprimality, and R3 has the fixed-numerator scaling;
  * Lemma S uses N(T)=gN, with the inverse T↦(N(T)/4)T, and "ES(p) iff Spec(p) contains a multiple of 4";
  * the blanket transport refutation is deleted;
  * v=(e+1)/4 sits inside the criterion, and the "first clause" fix is applied.

  The final fixes landed in 9ffec5aa2, after the last Astra report (368423daf). No Astra re-check of that commit exists. I
  checked it textually. That is adequate for a NULL with no master promotion.

## 7. Replays (independent, short; ≤90 s, `ulimit -v` 2 GB)

* The AMPLIFY §21 snippet gives 409: 105 vs 102, and 2521: 365 vs 630. Both match the note.
* AMPLIFY §3 prime pair: I recomputed p₀=50746823138761 from the stated parameters (SymPy):
  * p₀ is prime and ≡1 (840), as is q₀=2521;
  * A=254357, B=122426731, C=4543744;
  * 4dab=qe+1, tu=q²+4c²d, and the exact identity 4/p=1/(ACd)+1/(BCd)+1/(pABd) all hold.
* HEIGHT §10 base rows: GNU `factor`, as in §5 above.

## 8. Not checked

* I did no new full proof review. I relied on the 15 lane reports for the analytic arguments: the sieve and Kloosterman
  bounds in AMPLIFY §§7, 12, 20 and 21, van der Corput, and the abc→marked-point lemma. I also relied on them for the
  Schinzel/Dickson admissibility and for DEDEKIND_ES Thm 4.5.
* I did not rerun the lane scripts (`z91_height*.py`, `z91_amplify_*.py`, `z91_fresh_*.py`).
* I did not check the unchanged remainder of the OPERATIONS "Owed" paragraph beyond the swap from z90 to z91.
* I did no external literature or priority search.
