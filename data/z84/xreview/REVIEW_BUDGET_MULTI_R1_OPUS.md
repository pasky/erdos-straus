<code-review reviewer="anthropic/claude-opus-5-5" mode="smart" since="main">
A separate reviewer subagent was asked to review the changes in `git log main..`. Its request and review follow.

Request: review changes since main carefully (both form and substance) - analyze, critique, debate and challenge

Additionally (this augments, and must not weaken or replace, the baseline review above): Hostile cross-lab Claude Opus review of notes/z84/BUDGET_MULTI.md and scripts/z84_budget_multi_*. Check every proof step, F1-F4 falsifiers, scope, priority/literature, and replay key checks (cap any replay at <=15 min).

Commit log:
commit 729fa50e4fd4da24a08ba3ef545dc8fd0e3f34c9
Author: Petr Baudis <pasky@ucw.cz>
Date:   Sat Dec 5 00:54:00 2026 +0100

    z84: certify the all-window subgroup-budget miss and program forced-window packets

 data/z84/budget_multi/abelian.txt     |  17 ++++
 data/z84/budget_multi/baseline.txt    |  13 +++
 data/z84/budget_multi/ceiling.txt     |  27 +++++++
 data/z84/budget_multi/first.txt       |  28 +++++++
 data/z84/budget_multi/forced100G.txt  |  16 ++++
 data/z84/budget_multi/forced10G.txt   |  10 +++
 data/z84/budget_multi/forced10M.txt   |   5 ++
 data/z84/budget_multi/hunt.txt        |  18 +++++
 data/z84/budget_multi/packet.txt      |   3 +
 data/z84/budget_multi/panel.txt       |  51 ++++++++++++
 data/z84/budget_multi/segment100G.txt |  19 +++++
 data/z84/budget_multi/segment10G.txt  |  13 +++
 data/z84/budget_multi/small.txt       |  10 +++
 data/z84/budget_multi/ternary.txt     |   2 +
 data/z84/budget_multi/validate.txt    |  29 +++++++
 notes/z84/BUDGET_MULTI.md             | 144 ++++++++++++++++++++++++++++++++++
 scripts/z84_budget_multi_abelian.py   |  73 +++++++++++++++++
 scripts/z84_budget_multi_boxes.py     |  51 ++++++++++++
 scripts/z84_budget_multi_ceiling.py   |  74 +++++++++++++++++
 scripts/z84_budget_multi_first.py     |  45 +++++++++++
 scripts/z84_budget_multi_hunt.py      |  47 +++++++++++
 scripts/z84_budget_multi_packet.py    |  47 +++++++++++
 scripts/z84_budget_multi_segment.c    | 118 ++++++++++++++++++++++++++++
 scripts/z84_budget_multi_ternary.py   |  72 +++++++++++++++++
 scripts/z84_budget_multi_validate.py  |  53 +++++++++++++
 25 files changed, 985 insertions(+)

Review:
# Hostile cross-lab review (Claude Opus, R1): `notes/z84/BUDGET_MULTI.md` and `scripts/z84_budget_multi_*`

**Verdict:** I found no mathematical error after checking every proof step. Every replay I ran reproduces the saved files byte-for-byte. The remaining issues are about §0 metadata, triage, statement hygiene, and one reading of §5 that could mislead. **ACCEPT with minor revisions.** The review file named in the §0 `Review:` line does not exist yet. You can save this text there.

## 1. Replays (all `diff`-identical, ~6 min total, under `ulimit -v 6000000`)

**Segment engine (`segment.c`):**
- `small.txt`, `baseline.txt` and `forced10M.txt` match.
- The **full** `segment10G` (19 s), `segment100G` (3 min 10 s) and `forced10G` (57 s) runs also match.
- The census total is consistent: 179,468 + 14,036,239 + 114,455,512 = 128,671,219.
- I did not rerun `forced100G` because of the time cap; it is single-engine. `validate` rechecks its record primes with an independent divisor oracle.

**Python scripts:**
- `abelian`, `ternary`, `packet`, `ceiling` (15 s, 600 MB), `validate`, `first` and `boxes` all match (the `boxes` output is saved as `panel.txt`).
- `hunt` on t∈[1,1100) reproduces every record in that prefix of `hunt.txt`.

**Independent checks of my own:**
- p=3153419441929 is prime, ≡169 mod 840, and its least nonresidue is 41.
- For all 25 ceiling survivors I recomputed n with (l/k) directly. It agrees with the (l/p) shortcut the script uses, so the reciprocity step holds.
- The 91 examples check out:
  - 4·83²·11·17·149·199−91 = 152790772681 is prime and ≡1 mod 840.
  - 131+15521 = 91·172, and 131·15521 divides x.
- FHRSS Thm 1.1(2): I checked it against `sources/sieve/2504.20289.txt`. With f=u²+31v², D=−124, B=32, A=−31 and m=3·5·7·13·83², the conditions gcd(m,2DB)=1 and gcd(l−A,m)=1 hold (l+31 ≡ 32 at 3,5,7,13 and ≡ −60 mod 83).
- Maynard I Thm 1.1: the archived excerpt gives Q₁Q₂² < x^{1−}, Q₁¹²Q₂⁷ < x^{4−}, Q₁²⁰Q₂¹⁹ < x^{10−}. At exponents (1/16, 7/16) these come to 15/16, 61/16, 153/16, as the note claims. The theorem sums over factor pairs at fixed residue a=1, and the 1 mod d minus 1 mod 4d trick gives q≡3 mod 4.

## 2. Proof audit

**§1 Theorem A** — sound.
- CRT forcing: any forced k≤Q must contain some q_i to an odd power. Since q_i>Q/2, that means k=q_i.
- The valuations are exact: p+q_i ≡ 8 mod 16, and the base r gets exactly r^v.
- The distance bound ≥m_i/9 from b·d_i (|b|≤4) checks out for both o_i≤9 and o_i≥11.
- Equation (1) is algebraically correct; I re-derived it.
- In bound (2) the sieve dimension really is J+1: the forms L, p, R_j have distinct roots at every ℓ∤W, and every prime of W also divides W/D_i. The note correctly flags that dropping this extra dimension would break the comparison with U.
- The harmonic mass O(E/m_i) for the restricted prime follows from Brun–Titchmarsh at modulus q_i ≤ log P.
- The full-box ↔ ES equivalence holds because gcd(k,px)=1, so every solution with this x is a coprime A,B with AB|px and k|A+B.
- At-0 enlargement: residual primes have valuation 1, so a ±(1+2C) overflow lies inside [−m^γ,m^γ]; the reference to CAP_DOWN Lemma 3.1 is correct.
- Nit: the at-1 claim is vacuous unless ⌊c·m⌋≥1. State m₀ ≥ 1/c explicitly.

**§2 Theorem B** — sound.
- B.1: the recursion strictly increases the set, since equality would force B+⟨g⟩ ∋ t.
- B.2: the "inverse partners" step uses 2t=0. Budget exactly 2 is impossible from a positive seed because two copies of g would need one by parity. The C₆ mixed-seed example checks.
- B.3: the augmentation-ideal argument with fibre parity is correct, the sharpness example is correct, and the mixed-order product bound is correct.
- Ternary decoder: the slice-parity argument is right (independent columns take nonzero values an even number of times). The rigidity step 2(n−r′)≤n ⇒ r′=r is right.
- The k=91 group structure is correct: 83 = (−1, 5) has order 4 and is positive, and G/H = C₂×C₃².
- The ≤3-of-5 extraction is correct.

**§3 Theorem C** — sound.
- Inequality (4): I verified the bound K_j ≤ j∏d_l, the distinct-b_l factorial bound, and the convexity step min(az, 1−z) ≤ a/(1+a).
- The sharpness construction via BV on divisors or their complements works.
- The new ingredient is the valuation weight 1,1,5^r,7^r,…, whose first difference is zero, so all large primes contribute 1+O(l⁻²).
- The Rankin step works: P^{−σ/4} = exp(−(log P)^{2/3}/8) beats E·polylog.
- Positive endpoint: at the worst q≈Y the failure bound is L^{−1−ε′} per test, against O(L) tests, so the total is o(1). The positive density-one statement is correct.

**§4 (Dickson)** — sound.
- The excluded-g count is ≤ 2τ(D²)·s·τ(q−1).
- Admissibility holds, including at r|F.
- The Kummer–cyclotomic disjointness argument (commutators contain the translations because conjugation inverts them and their order is odd) is correct.
- 2 is a square and an m-th power, hence a 2m_i-th power.

**§5 ceiling certificate** — sound. It also has a large, hand-checkable margin:
- n=1 or 2 forces m=1, i.e. H must be the whole positive kernel. All 23 such survivors have |B| < φ(k)/2; the closest is k=1063 at 527 vs 531.
- n=3 at k=191: 95/3 is not an integer, and |B|=43 < 95.
- n=4 at k=455: |H| would have to be 144 or 48, but |B|=37.

Suggest putting this two-line argument in the note so the certificate does not depend on the BFS script.

## 3. Falsifiers F1–F4
- **F1 (odd squares):** correct. All letters, including 2 when k≡7 mod 8 and the n-axis, are positive. Theorem A, Theorem C's endpoint and the 91 supply clause all need a forced or negative sign, so none of them transfers. The five square controls give `-`.
- **F2 (numerator 8):** the 4x=p+k distinction is correct. The panel shows no hit for 11, 17, 131, 241.
- **F3 (composites):** 4545 uses n (B=13n) and 105 has an empty complete range. Both are as stated.
- **F4:** all 14 ★ primes plus the controls are present. At 3153419441929 the panel confirms the first hit at 127 (A=13, B=p) and the first p-free hit at 163.

## 4. Form, scope and triage issues (actionable)

1. **The `Review:` line cites a file that does not exist** (`data/z84/xreview/REVIEW_BUDGET_MULTI_R1_OPUS.md`). Write "none yet (R1 requested)" until it exists.
2. **The single triage label `BARRIER-BROAD` is wrong for a mixed note, and no FRONTIER text is proposed.** Suggested split:
   - **C** is BARRIER-BROAD as an extension of B4: large repeated bases plus a polylog universal budget. Rewrite B4's statement and checklist item 17 in place.
   - **A** and **§4** are BARRIER-SCOPED/METHOD-CX: a "first-J forced windows" strategy fails. That is one FRONTIER §6 line.
   - **§5's ceiling** is METHOD-CX/DATA.
   - The 91 supply clause and the density-one endpoint are not STATUS material.

   Also note that A is an **unconditional rough-cofactor analogue** of Z52D_FOURIER Prop B′, which needs Dickson. FRONTIER passages quoting B′ as "conditional only" should point to this.
3. **The §5 headline can mislead.** "No window meets the paid-subgroup test" sits next to the fact that a **strict Type II hit exists at k=163**, which is mentioned only in the F4 row. Put it beside the headline, so nobody reads this as "a hard prime for Type II".
4. **The Label line is missing inputs:** Brun–Titchmarsh, Siegel–Walfisz and Rankin (C, A), Mertens, and Chebotarev (§4). "Selberg upper sieve" appears in §2 but not in the label.
5. **"Sharp threshold" overstates the asymmetry.** Below the line the result is failure on a *positive lower density* of primes, not density one. Say "positive-density failure vs density-one success".
6. **"(★)" is undefined in this note.** Many sentences are cryptic ("the paid axis is free here", "marks", "anchors"). A three-line glossary would help readers of the master files.
7. **The replay block does not redirect stdout to the named files.** Also, `boxes.py` produces `panel.txt`, which is not obvious; map script → file explicitly.
8. **Priority for B.3 is unclear.** The note correctly credits Olson's method, but should cite the plus-minus weighted Davenport literature (Adhikari et al.; Marchan–Ordaz–Schmid). The odd-length signed zero-sum variant may already be known. No novelty is claimed, so this is low risk.

## 5. Debate points (substance)
- **Value of A:** misses at the first forced window were already common in the data (index 20 at 3361 in the CAP_BOUNDED census, 35 at 983880241 here). A's real increments are:
  - it is unconditional;
  - it controls the full box, including the paid index and full generation;
  - it contrasts ≥C(2m,m) splits with the need for more than c·m anchors.

  It is a method no-go, not progress on ES, and the note says so.
- **Practical reach of C:** for k ≥ p^δ, η·log₃k already exceeds ω(x). So C effectively says universal count criteria die at all large windows, which is unsurprising. The interesting regime is k ≈ polylog p. That is exactly where the endpoint's s ≈ log₃q appears, so the "matching" claim is meaningful there.
- **Value of the §5 refutation:** it only kills the exact count-test decoder, a narrow class, as the note scopes. Its value is as a guardrail against "multi-window count summation" proposals, not as evidence about ES.

**No master files were edited, which is correct for a lane agent.** The orchestrator still owes the WAVES/FRONTIER export after the triage is split.
</code-review>