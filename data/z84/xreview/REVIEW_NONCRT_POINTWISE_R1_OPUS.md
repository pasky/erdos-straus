<code-review reviewer="anthropic/claude-opus-5-5" mode="smart" since="main">
A separate reviewer subagent was asked to review the changes in `git log main..`. Its request and review follow.

Request: review changes since main carefully (both form and substance) - analyze, critique, debate and challenge

Additionally (this augments, and must not weaken or replace, the baseline review above): Hostile cross-lab Claude Opus review of notes/z84/NONCRT_POINTWISE.md and scripts/z84_noncrt_pointwise_*. Check every proof step, F1-F4 falsifiers, scope, priority/literature, and replay key checks (cap any replay at <=15 min).

Commit log:
commit 05f96079330062a3d0c319597eaeb35661ed3e2d
Author: Petr Baudis <pasky@ucw.cz>
Date:   Sat Dec 5 00:54:19 2026 +0100

    Cap three word fibres and raise the almost-all R coefficient to six sevenths

 data/z84/noncrt_pointwise/cells.txt    |     7 +
 data/z84/noncrt_pointwise/checks.txt   |     6 +
 data/z84/noncrt_pointwise/high.txt     |     9 +
 data/z84/noncrt_pointwise/panel.txt    |    55 +
 data/z84/noncrt_pointwise/spike.txt    | 13557 +++++++++++++++++++++++++++++++
 notes/z84/NONCRT_POINTWISE.md          |   228 +
 scripts/z84_noncrt_pointwise_cells.py  |    48 +
 scripts/z84_noncrt_pointwise_checks.py |   147 +
 scripts/z84_noncrt_pointwise_high.py   |    80 +
 scripts/z84_noncrt_pointwise_panel.py  |   156 +
 scripts/z84_noncrt_pointwise_spike.py  |   109 +
 11 files changed, 14402 insertions(+)

Review:
## Verdict

**Approve, with minor fixes.** The headline RECORD is that, outside O_ε(π(X)/log²X) primes, R(p) ≥ (6/7−ε)·M₀(p), and each C-parity is ≥ (3/7−ε)·M₀(p). I checked every step and found no gap. It replaces z80's C ≈ 0.7507. It is still PROVED only relative to internal, unrefereed z80 inputs (§3 enveloping sieve, §4.1/§5.2 Haar variance, corner transfer). I found no error in the side theorems T, S, M, §2.2 or T′. They are scoped honestly and are mostly negative or upper-tail statements.

**Branch scope.** `git log main..` contains one commit, 11 new files. The `lit_scout` deletions that show up in `git diff main..` are not deletions on this branch: main gained LIT_SCOUT after the branch point. The branch merges cleanly into main.

## Replay (under 15 min)
- `panel`, `high`, `checks` and `cells` all reproduce byte-identically. Total about 55 s; `high` is the slow one at 49 s.
- `spike.py` replays and verifies all 13,555 witnesses in 12 s and reaches `18433/128` against the bound `Mw < 72`.
- The primality certificate is valid. It is an N+1 test with a norm-unit check in (ℤ/N)[T]/(T²−PT+1), and F > √N. I also checked the ramified case (ℓ | P²−4): the order still forces ℓ ≥ F > √N.

## Theorem W (the record)
- **Poisson phase (4).** I re-derived the CRT phase. N/(tl) = r/(tl) + j/(tn) and 1/(tn) ≡ t̄/n + n̄/t, which gives (4).
- **Δ ≠ 0 for distinct small letters.** Δ is, by chart:
  - O: a−a′
  - D: 4(a′−a)
  - P: 64aa′(a−a′)

  The congruence g | Δ follows from multiplying the compatibility congruence by DD′.
- **Gcd identities.** D′K = Δ/g + DB′n gives (kK, n₀) | (kΔ/g, n₀). The P-chart claim "e | a−b₀j" follows from gK = 8a(r′+a) with e | a′, and b₀ is a unit mod e because (s₀, b₀) = 1.
- **Why Weil beats z80's BC estimate.** For fixed n, the m-sum is a smooth incomplete Kloosterman fraction along one progression. Completion gives √Y per n, while the trivial count is Y/A. Summing gives A·Y^{3/2}·X^{o(1)}, i.e. exponent x + 3y/2. Bettin–Chandee with ℓ² norms on these sparse supports gives Y^{39/20}/A, which is strictly worse. So the gain is real, not an artefact.
- **Equal-letter pairs.** They cost X^{2y−x}. That is below X exactly when x > 2s, which is the ordering condition middle < largest.
- **Geometry.** I re-derived it by hand:
  - tile 2s < x < 1/4 − 3s/2, area 1/112;
  - this is 3/7 of the central triangle;
  - 6 orders × 2/112 = 3/28, and 3/4 + 3/28 = 6/7;
  - parity: 3/8 + 3/56 = 3/7.
  - The upper-mean bound 24·log(7√7/18) ≈ 0.684 also checks.
- **Supersession.** The z80 BC tiles are contained in the new tiles, so 6/7 fully replaces z80 (T).
- **Falsifier screens F1–F4.** All pass. The theorem is about prime inputs only, allows an exceptional set (consistent with the R₈-zero rows), and uses coprimality only at prime inputs.

## Challenges and fixes needed
1. **The STATUS delta is incomplete.** It should also:
   - replace the dependency "Bettin–Chandee Thm 1" in STATUS:47 with Weil–Estermann;
   - reconcile the parity wording: STATUS says "d-parity", the note says "C-parity";
   - update the equilateral budget from `X^{19/12}` to `X^{4/3}` in STATUS:179 and FRONTIER:1172, 1168–1169 and 2796.

   This is orchestrator work at export.
2. **Citations I did not verify.**
   - The Thorner–Zaman Thm 1.1 parameters (`x^{32/37+.01}`) are not checked. Theorem S has classical fallbacks (Gallagher/Linnik-type bounds once no exceptional zero exists).
   - The FHRSS hypotheses are quoted from a preprint. The elementary part of that argument (no endpoint 2, since every prime factor of p+2 is 1 or 3 mod 8) is correct, and is replayed on 52 rows.
3. **Readability.** The writing is dense to the point of being opaque.
   - The F2 table cell ("positivity of the shadow alone actually transports") is close to unreadable.
   - Symbols are reused: `n`, `D`, `B`, `H`, `h`, `Y`, `s` each have two or three meanings.
   - The record is only the third clause of the Result line and sits after about 100 lines of side material. The title "What to damp…" does not signal it.
4. **Missing review file.** §0 points to `REVIEW_NONCRT_POINTWISE_R1_OPUS.md`, which does not exist yet. This review is presumably it.
5. **`cells.txt` geometry.** It uses a ≤ 9 and b ≈ 100, which is not in the central-tile regime. It is labelled EVIDENCE, but it gives no support to W's exponents.
6. **Possible follow-up.** On chart O both m and n run over smooth progressions, and u is fixed by (a, a′, g). A doubly smooth Kloosterman-fraction bound (Duke–Friedlander–Iwaniec / Deshouillers–Iwaniec type) might push past x + 3y/2 < 1 toward the conditional full coverage that z80 gets from BCR.

## Priority
The method is classical: an enveloping sieve plus Poisson summation plus a single-variable Weil completion. No external priority is claimed, and the note's literature search is explicitly non-exhaustive. That is acceptable for an improvement to an internal record.
</code-review>