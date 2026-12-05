<code-review reviewer="anthropic/claude-opus-5-5" mode="smart" since="main">
A separate reviewer subagent was asked to review the changes in `git log main..`. Its request and review follow.

Request: review changes since main carefully (both form and substance) - analyze, critique, debate and challenge

Additionally (this augments, and must not weaken or replace, the baseline review above): Hostile cross-lab Claude Opus review of notes/z84/WORD_SIGN.md and scripts/z84_word_sign_*. Check every proof step, F1-F4 falsifiers, scope, priority/literature, and replay key checks (cap any replay at <=15 min).

Commit log:
commit 40e85eb1fc90998ca3eb7b8bf51a05db347dcf13
Author: Petr Baudis <pasky@ucw.cz>
Date:   Sat Dec 5 00:54:02 2026 +0100

    Force interior words from packed small divisors and classify the negative 11 cores

 data/z84/word_sign/cores.txt     |  11 +++
 data/z84/word_sign/heights.txt   |   2 +
 data/z84/word_sign/panel.txt     |  75 +++++++++++++++++++
 data/z84/word_sign/rescue.txt    |   1 +
 data/z84/word_sign/sharp.txt     |   2 +
 data/z84/word_sign/small.txt     |   2 +
 data/z84/word_sign/supply.txt    |   3 +
 notes/z84/WORD_SIGN.md           |  91 +++++++++++++++++++++++
 scripts/z84_word_sign_check.py   | 151 +++++++++++++++++++++++++++++++++++++++
 scripts/z84_word_sign_cores.py   |  40 +++++++++++
 scripts/z84_word_sign_heights.py |  21 ++++++
 scripts/z84_word_sign_rescue.py  |  17 +++++
 scripts/z84_word_sign_sharp.py   |  18 +++++
 scripts/z84_word_sign_supply.c   |  59 +++++++++++++++
 14 files changed, 493 insertions(+)

Review:
I found no fatal flaw in `notes/z84/WORD_SIGN.md` and nothing that touches ES itself. Every proof step checks out and every replay reproduced its output exactly. There are six things to fix: two are substantive (the triage label and a missing in-repo comparison), the rest are smaller.

## What I re-ran (about 20 minutes in total, no single run over 15)
- The main check script (its default run and `--small 3000000`), plus the `cores`, `heights`, `sharp` and `rescue` scripts. All matched the files in `data/z84/word_sign/`, both exit codes were 0, and all their asserts passed.
- `z84_word_sign_supply.c`, compiled with `-Wall -Wextra -Werror`, run normally (14 s) and with `-DEULER_AUDIT`. Both outputs matched `supply.txt`.
- Four checks of my own that don't reuse the authors' logic:
  - **Length cap for the abstract cores:** with the cap raised by 3, the longest core is still 3 at 11 and 7 at 23, and the counts stay 6 and 72. A brute force at 11 with no pruning, up to length 5, also gives 6.
  - **Sign rule on composites:** "4 divides some slot" matched "Jacobi(a,n) = −1" in all 141,053 tested cases (outer r < 40, n ≡ 1 mod 4 composite, gcd(a,n) = 1).
  - **Theorem B and the middle-11 test on large primes:** 6,000 random primes p ≡ 1 mod 24 between about 10⁸ and 10¹⁵, checked against literal divisor enumeration. Zero mismatches; 248 misses and 2,709 hits in the non-residue mod-11 fibres.
  - **Example primes and falsifier panel rows:** the rescue prime 3,819,481 is prime and 17,401,609 = 47·370247 (so it sits correctly among the F3 composites). The F4 claims about the reservoirs at 3153419441929 and the CAP_ZERO prime match the panel.

## Proof steps
**Theorem A — correct.**
- Row 1: the sign checks (squares mod q, target −p/4 is a square, 4 | p+q, t = 4d divides p+r, a ≡ −1 mod r, m ≥ 3) all hold.
- Row 2: each eligible prime's residue mod q matches its residue mod 4, which forces d ≡ 3 mod 4.
- Block growth: the overlap average gives more than a 3/2 factor per step, at most ⌈log_{3/2} g⌉ steps per block, and N ≤ g holds automatically.
- Kneser step: correct with the stabiliser of the whole product set; index ≤ D.
- Both repair arguments, the count of distinct words, and the asymptotics (they need C > 1) are fine.
- The sieve and second-moment supply argument, including Chebyshev on 4Q/M + 4y², is standard and correct.

**Theorem B, the middle-11 test, and the bound of 7 at 23 — correct.** The stabiliser argument and the a = 22 switch back to the 11 word both hold.

**F1–F4 falsifiers — all handled correctly.** F1 is especially clean: for an odd square n, every odd ℓ dividing 11s²+1 is a square mod 11, so the middle test always misses.

## Defects to fix
1. **Wrong justification in the Theorem B proof.** "At most three −b³ (four have exponent 2)" is wrong reasoning: three copies already give −b⁹ = −b⁴, which is forbidden (e.g. 2³ ≡ 8 when b = 4). The conclusion survives, because the all-three case is excluded anyway. It should read "at most two −b³".
2. **Triage label contradicts itself.** The note says "RECORD" but also "STATUS delta: none". No quantity in STATUS is improved. It should be NULL/DATA (a WAVES line only), plus possibly a FRONTIER pointer (see item 3). It does not belong in STATUS.
3. **Missing in-repo comparison.** `LONGSHOT_PIGEONHOLE.md` already has two relevant results:
   - Prop 1.4 is a Kneser covering criterion that is linear in the subgroup index. §1.5 says that between log and linear there is no structure-only guarantee without a general-position input.
   - Thm 2.2 shows that certificates built from prime factors below the modulus, plus one opaque cofactor, fail on a positive proportion of primes.

   Theorem A's real idea is exactly that general-position input: distinct small integers below q are distinct residues. That gives an intermediate regime, s ≈ q^{o(1)}, between log₃ q and linear. Theorem A is also inside the class covered by Thm 2.2, so it cannot apply to almost all primes. The note should cite both, and `B2_ACROSS_FIELDS.md` row 9. This is the honest headline of the result, and it is FRONTIER-worthy as a method note, not a STATUS item.
4. **The first test is vacuous in row 2.** There z is a non-residue and 2 ≤ D (since D ≥ 4), so z is never in the index-2 subgroup and a repair is always required. The note should say so.
5. **§2 never says p is prime.** Theorem B in fact holds for composite n with 11 ∤ n, given the sign rule I checked above. State either scope explicitly.
6. **Clarity.**
   - "Theorem A/B" collides with "z83 A/B" in the same note.
   - "z83 A gives access … at every sufficiently large prime" leaves out that z83 A is ineffective. It is also irrelevant to the conclusion that ES holds, so drop or caveat it.
   - "the first row exits at the root" is obscure.
   - The prose is very dense and needs a plain-language pass.

## Process
- The branch is behind main (main has the merged lit-scout commits), so `git diff main..` shows about 6,000 phantom deletions. Merge or rebase; don't fast-forward main to this tree.
- The review file the note points to (`data/z84/xreview/REVIEW_WORD_SIGN_R1_OPUS.md`) doesn't exist yet. Save this review there.

## Literature
The note claims no external priority, which is appropriate. Growing subset-product supports with Kneser is standard additive combinatorics (Kneser; Olson-type and Erdős–Rényi covering). Theorem B is in the same spirit as the classical divisor criteria for Type II solutions.

## Verdict
Substance is PROVED as scoped, and the CERTIFIED finite claims reproduce. Fix items 1–5 before export; not for STATUS.
</code-review>