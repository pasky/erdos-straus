<code-review reviewer="anthropic/claude-opus-5-5" mode="smart" since="HEAD~1">
A separate reviewer subagent was asked to review the changes in `git log HEAD~1..`. Its request and review follow.

Request: review changes since HEAD~1 carefully (both form and substance) - analyze, critique, debate and challenge

Additionally (this augments, and must not weaken or replace, the baseline review above): Hostile cross-lab Claude Opus review of R2, notes/z84/WORD_SIGN.md §§4–6 and scripts/z84_word_sign_{cross,private}. Check the GRH count criterion, multi-window Bonferroni/CRT normalization, constants, exceptional-set rate and conditioning, PC vs word and normalized geometry crosswalk; F1–F4, priority and scope. Replay key checks (total replay <=15 min), no changes to files.

Commit log:
commit 7cca46ea84218180ee358191ca0f135baa29dee5
Author: Petr Baudis <pasky@ucw.cz>
Date:   Sat Dec 5 01:30:04 2026 +0100

    Amplify private word and PC windows across nonresidue profiles; separate canonical word faces

 data/z84/word_sign/cross.txt     | 85 ++++++++++++++++++++++++++++++++++++
 data/z84/word_sign/private.txt   |  4 ++
 notes/z84/WORD_SIGN.md           | 69 +++++++++++++++++++++++++++--
 scripts/z84_word_sign_cross.py   | 93 ++++++++++++++++++++++++++++++++++++++++
 scripts/z84_word_sign_private.py | 49 +++++++++++++++++++++
 5 files changed, 297 insertions(+), 3 deletions(-)

Review:
**Verdict: accept with minor fixes.** I found no mathematical error in §§4–6. Every proof step I checked holds, both replays reproduce the committed data exactly, and an independent re-implementation matches every count. All the fixes concern scope wording, calibration and provenance. Nothing touches ES. The DATA triage and "STATUS delta: none" are correct. No files were changed.

## Replay (about 10 s in total)
- `z84_word_sign_cross.py`, run from the repo root, matches `cross.txt` byte for byte. Run from `scripts/` it fails on a relative path; that is my error, and the note does say "from repo root".
- `z84_word_sign_private.py` matches `private.txt` byte for byte.
- **Independent check** (`/tmp/r2rev/indep.py`). It uses its own word search: sympy divisors, middle letters read off `mp+1`, and every decoder checked with exact `Fraction` arithmetic. It finds the I_q word face by enumerating `r | A+1` rather than relying on the note's "r = −p mod A" uniqueness argument. Results:
  - The I_q word face rescues 4 of 27; a word using q itself as a letter rescues 14.
  - The joint misses are {3361→29, 31081→13, 225289→41}.
  - The largest least negative outer prime over all 232 rows is 599, at 3622081.
  - In `private.txt`: Proth holds (a odd, a < 2^h, 11^((p−1)/2) ≡ −1), p ≡ 1 (mod 840), and D factors into packet primes other than the held-out ℓ₀, each to the first power. Full support mod 4k holds at k = 11, 91, 459; m ≡ 2 (mod 4), t ≡ 8 (mod 8)… precisely t ≡ 4 (mod 8); t/4 is not a square.
- I also checked the §6 table algebraically. The mt−1 slot gives 1/(re) + 1/(rAe) + 1/(pAe) = (mp+1)/(pAe) = 4/p, using (mr−1)(mt−1) = mp+1. The r-slot and m-slot reductions to the GEOM Type I/II parameters also check, and the γ-normalisation agrees with GEOM Remark (ii).
- At 7681 I decoded the I_q solution by hand: e = 13, b = 11, m = 899, d = 15, t = 94. Its denominators (2145, 18330, p·13442) do not fit the word pattern (re, rAe, pAe). This confirms that the word face is a strict subset of the lattice line, as §6 says.

## Substance

**§4 count test (rel. GRH).** Correct.
- The prime-sum error √y·log²(4qy) ≍ (log q)^4.5 is o(M), with M ≍ (log q)^5 / loglog q. The margin is thin but sufficient.
- Projecting onto the index-2 subgroup E with (1+η)/2 is right: both χ̃ and χ̃η are nonprincipal.
- The arc bound is right: Σ|1+χ+χ²|² = Σ(3 + 4Re χ + 2Re χ²) gives (3/2)M, and row 1 has odd order so χ² is nonprincipal. Row 2 gives M. The arc counts are therefore 1/6 and 1/4 of M.
- q·e^(−cM) < 1, so Fourier inversion covers all of E.
- The mod-4 sign in row 2 is automatic via the graph E. The PC claim holds in row 1, since E ∪ pE gives every unit.
- Reciprocity for the population step checks.
- The LLS Cor. 1.1 citation matches the in-tree source.
- The relabel "rel. Dirichlet GRH (Lean-checked per LIT_SCOUT)" is consistent with LIT_SCOUT's proposal.

**§5 private-window theorem.** Correct; I checked every constant.
- E|(1+χ)/2| ≤ 1/√2, so 1 − w ≥ 0.2829. Times 29/42 this gives 0.19533 > 0.195, as stated.
- The margin is 0.0703 against 1/15 = 0.0667, so the character count (CT)^h = e^(hL/8 + O(h)) is absorbed.
- K·e^(−2L/15) ≍ (log X)^(1/8 − 2/15) / L = (log X)^(−1/120) / L, which is O((log X)^(−1/130)).
- Bonferroni at even R with weights in [0,1] is valid by thinning. The tail at R ≥ 100hL is ≤ e^(−100hL).
- The term count is X^o(1): P = e^O(T) and R·log V ≍ (log X)^(1/8 + 6/7).
- Roots are distinct per band prime, so the product ∏Z_i = ∏(1 − u_ℓ) is exact.
- Discarding inputs with ℓ² | p+k costs O(K·X/U), which is negligible against 2^(−K).
- The 200ΣZ < 1 implies good-window step is right: holding out ℓ₀ costs at most a factor 100 because w ≥ 1/100.
- The unconditional bound is honestly an integer count, losing a log factor. The GRH sharp term only needs a prime-in-progression count mod P·d, with P = X^o(1).
- The BUDGET_MULTI comparison is valid. That progression is 1 mod 840, and the dyadic sublist avoids its fixed signs at 13 and 83.
- The two-window design is essential. With one window, K·e^(−L/15) diverges. The note should state this; it is the real content of the "factor 9" trick.

## Issues to fix
1. **The §0 header is no longer accurate (form).** The new Result line drops the R1 headline results: the §1 packing theorem and the §2 exact outer-11 classification. The Label replaces the named inputs (Kneser, the z83 dictionary, BV, the linear sieve, PNT, Dirichlet) with the self-referential "rel. §1–3 inputs". AGENTS.md §3 requires named theorems. Restore both.
2. **"Almost all" scoping is missing from the Result line.** As written it reads like a pointwise statement. State it as "for all but O(X·2^(−K)) primes in (X, 2X] in each Mordell class (unconditional); asymptotic B_X·2^(−K) rel. GRH" (AGENTS.md: "almost all p").
3. **There is no calibration against known exceptional-set bounds.** The unconditional rate X·exp(−c(log X)^(1/8) / loglog X) is far weaker than Vaughan's (1970) N·exp(−c(log N)^(2/3)). Add the sentence BUDGET_MULTI already carries ("no improvement over Vaughan's almost-all ES estimate").
4. **The "sharp frequency" is an artefact of the QNR indexing, and the note should say so.**
   - The word construction needs only full support mod 4k. For any such D: D ≡ 1 (mod 4), D ≡ −1 (mod k) and k ≡ 3 (mod 4) give (D/p) = −1 regardless of (k/p).
   - The main term therefore counts only primes where the certificate is vacuous.
   - Using all 2K windows would give a *better* unconditional exceptional bound, X·e^(−(2/15)KL) instead of X·2^(−K).
   - "Asymptotic to the all-residues frequency" should not be read as structural.
5. **The asymptotic thresholds have no finite content.** The 0.0036·L margin must beat log(200·252) ≈ 10.8, which needs L ≳ 3000, so X > e^(e^3000). The R·log V = o(log X) step carries a constant around 1600. Say this explicitly next to "not numerical validity of the asymptotic cutoff".
6. **The F4 screen reporting is selective.** Of the 52 controls, only 5 have a private slot word (1590284203561, 83449, 4367159449, 4071162211201, 152790772681), and only 4071162211201 also has PC. The note spotlights that one success; it should state the 5/52 and 1/52 rates. On odd squares the screen is vacuous by construction, because the Jacobi filter skips them. The algebraic F1 argument is what carries that check, and it is correct: (ℓ/k) = (−k/ℓ) = 1, and k ≡ 3 (mod 8) is not a square.
7. **Provenance for the CERTIFIED join.**
   - The join was computed by a single engine; cite this independent replay or add one.
   - `0e7bf0513`, `908bad571` and `a04b4982a` are reachable only from `side-agent/*` branches, so the replay breaks if those branches are pruned before they reach main.
   - The output line "direct faces 13 None (3,3,2)" (13 is an II₁ zero with q = 2) is not explained in the note.

Priority: no claim is made, which is appropriate. Fourier covering by random subproducts is classical (Erdős–Rényi). The "R2 review owed" line is correct and should be updated once these fixes are applied.
</code-review>