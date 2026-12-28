# z125 NEWS — Opus 5.5 review of working draft (pre-fixes)

Reviewer's report, not a revised statement. See the author's dispositions at the end of the corresponding note.

## Review of `notes/z125/NEWS.md` and the proposed z125 WAVES entry

 **Verdict: accept with fixes.** The §2 deduction holds up. It misses two sharper options, though, and §3's ranking needs one change and one demotion.

### A. Mixed-colour application (§2)

1. **The deduction checks out against Pouly 09874 Thm 1.1.**
   - δ = .00004 < 1/19926.
   - The interval (1.1) is [1/10 + 17δ/5, 245/2442 − 1273δ/407] = [.100136, .100203], which contains [.10018, .10020].
   - ν = .10001 < inf I − 4δ = .10002.
   - B depends only on q (every colouring of q/840), so it is shared across all r, as (1.2) requires.
   - −3 and −7 are units at primes ≥11, and different v give different (q, r) pairs.
   - Using a composite r (not just prime r) is right, and it covers more moduli than (1.4) suggests.
   - The Cauchy–Schwarz absorption is fine.
2. **Slip in the quotient count.** `|B| ≤ 2^{ω(q/840)}`, but `|B/B|` counts quotients. At each prime the quotient is one of 1, 3/7 or 7/3, so `|B/B| = 3^{ω(q/840)}`, not τ(q). This is still X^{o(1)}, so the conclusion survives, but "τ(q) classes, hence X^.10001 quotients" mixes up |B| and |B/B|.
3. **Sharper options the note misses.**
   - **The other rows of the same theorem.** Pouly also states a row at level .50001 with band [.10004, .10029] and any ν < .1. That band is about 12× wider. More generally there is a whole family δ ↦ I_δ. Absolute bounds add, so finitely many rows can be used together. The note presents one sample row as if it were the only option.
   - **Pouly 10261 Thm 1.3 does cover part of the list.** It handles the degenerate slice where one colour is small. If d₃ ≤ X^κ/840, take e = 840d₃ and (a, b) = (−7, 1). The class is then in R_q(X^κ), with level up to 1/2 + 1/19200 ≈ .500052 and no band condition. "Not arbitrary CRT colourings" is true, but it hides this slice.
4. **State the real novelty.** THIN_DISP §6's .50098 needs **well-factorable weights for each colour**. G11_OMEGA2 §7 says explicitly that λ_mix is not known to have this. Pouly's band gives absolute bounds with no condition on the weights, and that is its only advantage. "Differently splittable lists" obscures this.
5. **Vague wording.** Replace "rescale … slack if needed" with: apply the theorem with ambient 2X and a closed I strictly inside I_δ.

### B. Ranking of directions (§3)

1. **Item 3 should be demoted to "not recommended", not "check first."** The gain over BV is at most .00004 in level. That is below a quarter of one grid unit (1/6000 ≈ .000167) in the optimisation behind Theorem E. It only covers moduli up to X^.50004, so the MR⁻ input at .578 is untouched. You can conclude this without any audit.
2. **Consider swapping items 1 and 2, or ranking them equal.**
   - Item 1's only positive evidence is selected on rows already known to succeed; CORNERS §3 says so itself.
   - CORNERS' screen notes that its last condition still tests B2, and its machinery is Type II.
   - Item 2 aims directly at ES, has a ready negative control (733, N = 95922), and a decisive first test.
   - If item 1 stays first, add an explicit kill criterion.
3. **Ambiguous references.** In item 1, "(3)" and "the extra two turns in §2" refer to CORNERS. Within NEWS, §2 is the analytic section. Write "CORNERS (3)" and "CORNERS §2".
4. **The control primes are mis-described.** 31081, 225289 and 231961 are the three rows with the largest first match (e = 15, 31, 39). "First additive window failing" also describes 15 of the 27 rows. Say "largest first-match e".

### C. Other scope issues

- **Arksine three-tests:** "bounded small-source transfers" is wrong. Thm 1 has transfers failing for all 3 ≤ n ≤ (log p)^{2/3−ε}, a range that grows. "Many primes" means ≥ X^{1−η} primes p ≡ 1 (840) in (X, 2X]; say so.
- **Confirmed against the sources:**
  - Yan's limits: the second-wheel run to 10²⁰ is "not yet complete", and the C sieve plus the square-skipping step sit outside the Lean check.
  - Horinouchi–Tanaka–Marumura Thms 7–8.
  - Signed-sums Thm 1, with group order ≤ 4n+2.
  - Type II note: the Mizony–Gardes credit and the strict-order condition.
  - Sutherland's page: 70/88 at 2026-12-27 17:27 UTC.
  - Math Notes 1729: the Thm 1.1 statement and the Dec 16 date.

### D. WAVES entry

- At 5 lines it is within the cap, and its `R` line correctly says the review is pending.
- "387 checks underway" will mean nothing to a reader. Write "openai/math #387 BSD Lean replays (unrelated to ES)", or drop it.
- Align the analytic clause with A.4: "absolute bounds with no factorisation needed, level .50004 only".

### Coverage

- **Read:** NEWS in full; the WAVES diff; CORNERS §§0–4 skimmed, plus `data/z125/corners.tsv`; G11_OMEGA2 §0, §7 and part of §8; THIN_DISP §6, the Corollary MR-box text only; Pouly 09874 pp. 1–3; Pouly 10261 (1.3)–(1.4); Dai–Li 10116 §1.1, Thm 1.1 and §1.5 excerpt; Horinouchi Thms 7–8; Yan's README; the three Arksine statement lines.
- **Not checked:** Wang, Bhattad, Nichols; Rubinstein's figures (no match in `pinned.md`); proofs in mean.tex; OFFAXIS beyond the 733 example; CORNERS' checker was not run.
