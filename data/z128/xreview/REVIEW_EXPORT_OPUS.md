# z128 master-export review (Claude Opus 5.5, hostile, cross-lab)

Pin: `a9bbb80c2` (export), diff `752b47eba..a9bbb80c2 -- STATUS.md WAVES.md FRONTIER.md OPERATIONS.md`; source notes at that pin.
Method: reading only (`git show`, `git diff`). No computation, no replays, no upstream proofs re-derived. I ignored the
placeholder "Export review pending", as instructed.

## Verdict: ACCEPT-WITH-FIXES

No serious problem found. No changed line claims or suggests ES, a bounded cap or a p-only improvement. Every record I
checked against its source §0 states the right quantity, scope and support. The labels match the sources up to
compression. The z127 BANK §8 refutation is correctly limited to keeping the divisor richness. One gate/label issue
(WILD §2.1) and one under-specified §0 sentence need fixing before the director replaces the placeholder.

## Required fixes (by location)

1. **STATUS §1B (λ row, z128 WILD clause) and FRONTIER §5 (same clause): mark the partial review.** All five WILD
   reviewers (A–E) checked §2.1 only in outline or as a sketch. E did not check the forward-end small-c case, the ψ-mixing
   variance or the t>b/2 bracketing line by line, and A W1 flags the same case. §2.1 was then expanded after the reviews
   and has not been re-reviewed (WILD §0). The WAVES R line says "Supplementary WILD §2.1 audit pending", but the master
   rows say only "Opus-reviewed". "rel. … metrical CF inputs in §2" also reads as if these were external inputs, when they
   are new proofs in the note. Replace with: "metrical CF endpoint facts proved in §2.1 (expanded after review;
   **§2.1 cross-review owed**)" until the supplementary audit lands (AGENTS §3: "cross-review owed").
2. **STATUS §0, the sentence "Separately, §1B gives shifts ≤p^{1/(4√e)+ε} with polylog-sized root primes …".** As
   written it says nothing about the cap, so it is nearly empty, and the export dropped the z127 LEAST log-cap from §0.
   Per OVERFLOW's own STATUS delta, say instead: "At large p≡1 (8) without GRH one shift ≤p^{1/(4√e)+ε} has
   `log(1+cap) ≪ (log log p)^C` (z127 LEAST §§5–8), even with root primes all ≤(log p)^C (`notes/z128/OVERFLOW.md` §1,
   at N≍log p/(log log p)^β)".
3. **FRONTIER §6, SCARCITY line: "shares any one of its three levels with any mark".** The source (SCARCITY §0, §4)
   says **labels** (k, m, W, in every mark role), not levels. Change it to "labels".
4. **STATUS §2 item 6: "pointwise log-cap ≪log₂R·log₃R … without Chowla".** The Chowla contrast belongs to the
   root-1/prime-power clause, so this phrase mixes supports. Add "(unrestricted root support)", or drop "without Chowla".

## Minor / optional

* STATUS §4 SCARCITY item: add "(posed as a question)" after "target". This matches SCARCITY's triage and the FRONTIER
  §7 wording.
* FRONTIER §7 "Repeat a whole-cofactor switch": one clause from SCARCITY's scope would help, "thinning the level or a
  sparse set of hard inputs is not ruled out". WAVES z127 has it; FRONTIER does not.
* STATUS §1D / FRONTIER: the old pointer "see also z116 §19 compact launch" was dropped together with the 53/36 bound.
  Either restore it or point to REMAINDER §§1–3's compact-drop assertion, which was not promoted. Information loss only.
* OPERATIONS z128 header: "authorized pushing main through z127 …, then z128" can be read as a push authorization for
  z128. Say explicitly whether z128 has been pushed or is authorized to be.
* OVERFLOW's §0 STATUS delta says "z85 A rel. Dirichlet GRH has polylog shift". The master correctly says z85 **B**. The
  note's typo should be fixed in the note, not in the master files.

## Checked and found consistent

* **SMALL:** the `log U·log₂U` rate for all n as rad(n)→∞, at U=log R without GRH and at log₂R rel. GRH (LLS). The
  ℓ-clause at p≡1 (8) has `log(4x−p)≪U^51`, "not shown <p", and the sign caveat on the other components. Its labels
  (G with Landau–Page, Linnik, BV, sieve, PNT for nonreal characters, z81 P) are right, with seven audits A–G. z85 A, the
  Chowla clauses, z120 P, z127 LEAST and z85 B are kept with their own supports. The STATUS §0 R-form translations are
  correct.
* **OVERFLOW §§1–6:** uniform in N≥N₀; subpower only as N→∞, not for fixed N; absolute C, N₀. **§8:** a single prime
  power, q≤p^{θ(1+γ/8)}, k≤p^{(4−γ)θ}, polylog log-cap, γ>0 absolute. No GRH, no onset, "no cap-only gain". Comparisons
  with z120 P, z127 LEAST and z85 B are proportionate.
* **REMAINDER:** only the ℓ-form K_gen exponent changes, 53/36→47/32 (1.4722→1.46875; it stays below K_sub's 3/2).
  The proof is effective, and the label matches §0 (Linnik included). §5 is not promoted, and the WAVES line correctly
  says it gives no debt control.
* **WILD:** apart from fix 1, 39.954/π² for q≥(log p)^17 without GRH and for any growing q rel. GRH. 165/(4π²) is kept
  for the rest. "q-form only, not p-only" matches the §0 crossover statements.
* **SCARCITY:** the refutation covers all triples and both types for x≤Cp, p∤x, outside a power-saving set; the supply
  and both LEAST/BANK records stand. §3's `O_A(X/log^A X)` matches its theorem; §4 is one-step only. The credit to z80
  EXTREME is present.
* **SWAP / REVERSE / CORNERS:** each is placed as an Assessment or BARRIER entry with a PROVED rel. §0 sub-claim. SWAP's
  "from shrinking k, not divisibility", "credit exceeds p^c" and its GRH label match its §0. The REVERSE L^{1.64} count is
  from its §6 Corollary; the GRH (Ankeny) is needed only for the ℓ-clause at all p. CORNERS (6) is MIDDLE (6) at r=3,
  i.e. `(3−1/15)√p+1`, and the 3360 and `4ab−1∤bp+3` conclusions match its §0.
* **Caps and counts:** STATUS is 250 lines (at the cap). The WAVES z128 entry is 9 lines. There are 13 lanes plus 2
  director notes, which matches the 15 notes. The 70 xreview files match "70 Opus reports". The edit to the dated z127
  WAVES "→" line is a correction, which is allowed.

## Not checked

The upstream analytic inputs and the proofs inside the notes; the specialist reviews' contents beyond their §0 summaries
(except WILD A–E coverage of §2.1); any replay; quota/usage figures; priority; the §§1A,1C,1E–F, §3 sections and
unchanged FRONTIER text, beyond spot checks.
