<code-review reviewer="anthropic/claude-opus-5-5" mode="smart" since="main">
A separate reviewer subagent was asked to review the changes in `git log main..`. Its request and review follow.

Request: review changes since main carefully (both form and substance) - analyze, critique, debate and challenge

Additionally (this augments, and must not weaken or replace, the baseline review above): Hostile cross-lab Claude Opus review of notes/z84/CAP_TO_ZERO.md and scripts/z84_cap_to_zero_*. Check every proof step, F1-F4 falsifiers, scope, priority/literature, and replay key checks (cap any replay at <=15 min).

Commit log:
commit e746b65b8c26ecdbeae832dd09678ad9b3aa4465
Author: Petr Baudis <pasky@ucw.cz>
Date:   Sat Dec 5 00:54:01 2026 +0100

    z84 cap: separate movable root exchange from chords and obstruct full short windows

 data/z84/cap_to_zero/boxes.txt       |  45 ++++++++++++++
 data/z84/cap_to_zero/chords.txt      |  53 ++++++++++++++++
 data/z84/cap_to_zero/prefix.txt      |   8 +++
 data/z84/cap_to_zero/transport.txt   |   8 +++
 notes/z84/CAP_TO_ZERO.md             | 115 +++++++++++++++++++++++++++++++++++
 scripts/z84_cap_to_zero_boxes.py     |  52 ++++++++++++++++
 scripts/z84_cap_to_zero_chords.py    | 115 +++++++++++++++++++++++++++++++++++
 scripts/z84_cap_to_zero_prefix.py    | 109 +++++++++++++++++++++++++++++++++
 scripts/z84_cap_to_zero_transport.py |  66 ++++++++++++++++++++
 9 files changed, 571 insertions(+)

Review:
**Verdict: accept with minor fixes.** I found no mathematical errors. Every proof step in §§1–4 checks out, all four replays match the committed data exactly, and nothing in the note claims ES. What needs fixing is citations, triage, wording, and a few readability gaps.

## Replay (cap was 15 min; each script took under 1.5 s and under 55 MB)
- `chords`, `boxes`, `transport` and `prefix` each produce output identical to `data/z84/cap_to_zero/*.txt`.
- **Symbolic checks I ran myself (sympy):**
  - the cancellation-line formulas for `u`, `R_x` and `R_y`;
  - `(R_x−h)(R_y−h)=(x−h)(y−h)`;
  - the reflection identity `x(x+J)/y = ktr'a`.
- **Separation family:** at every `j<30` with `p` prime, `R=44a·15t−1`, `R>p(p−1)/2`, and `11tRa > p²/4+3p⁴/16` all hold.
- **Window relocation:** I built 142 inputs from 6 primes. Each started from a `c=1` integral ES orientation and was pushed 3 exchanges outward. Every one came back to root 1 with `p/4<x≤9p/16`. The 2521 seed stops at root 17, smaller neighbour 1047.
- **Independent brute force (my own code, not the lane's):**
  - 8/11, 8/17, 8/131 and 8/241 have 0 positive solutions.
  - 2521 has 9 positive solutions, and the least reduced numerator at cap 0 is 15. Both match the note.

## Substance, by section
- **§1 root exchange.** All of these hold:
  - `(l,kab)=1`, `c|n²`, `r|d` (via `(r,k)=1`) and identity (1);
  - `r'>0` and positivity of `b'`;
  - `c|p²` and `p|kab'` at `r'=1`;
  - `J` and the squareclass invariance;
  - coprimality and unchanged `k,l,t` on the `c=1` branch;
  - `l≡3 (4)`, so the multiplier exceeds 2, which gives convexity and the "ES iff stopping root is 1" claim;
  - the `9p/16` bound.

  The separation family holds too:
  - roots are `{R,1}` and the reduced root is exactly `R`;
  - the `3375/7744` bound;
  - the squarefree-density sketch is the standard Hooley/large-square argument.

  **Challenge:** the separation lives entirely inside a residue class that a polynomial identity already solves: `(11ta, 11t, 11pa)` is integral for every `t`. It says something about transports, nothing about ES coverage. The note says "reverse-engineered", but this deserves a louder sentence.
- **§2.**
  - **Node lemma:** correct. The non-vanishing and linear-restriction arguments work, and the specialization multiplicities check out.
  - **gcd bound `≤p(p−1)/2`:** correct.
  - **Scope of the word obstruction:** correctly limited to prime `R`. For composite `R` only the single-chord statement holds, and the body says so. The Result sentence could be misread as covering more.
  - **Local escape:** valuations verified (`Q_z≡h mod s²`, `v_s(u)≥1`).
- **§3 rigidity.** The degree descent is correct, including both cases of `K+2L+H_d+2V=0`, positivity of the exchanged roots, and the repeated-factor sign argument. The step "the gcd agrees with a polynomial on a subsequence" is only sketched; it works because the factor is bounded and pigeonhole applies. This is the classical Vieta/Markoff degree descent over `ℚ[T]` and should say so.
- **§4.** All of the following check out:
  - the three-branch coverage of every `x>p/4`;
  - the Jacobi kill (`m=4A₀−1` makes every letter of `A₀` positive);
  - forced `q` only when `c∈{−m,−m⁻¹}`, with `q∤A₀`;
  - the `p^i w` reduction when `q|m`;
  - the root counts `|i|^{ω(m)}` and `τ^{O(log(E+2))}`;
  - the excluded lifts `2(Y/q+1)<q`;
  - Dickson admissibility, with roots `0,−m,−1/m`;
  - the colour-elimination exponent `1−1/(2h)` and the powerful-part sum.

  It is consistent with z83 Theorem T, whose window needs exponents of order `λ(m)`, far above `E`.

  **Missing literature:** the Jacobi positivity of the factors of `4A−1` is the classical Mordell/Yamamoto/Schinzel quadratic-residue obstruction to ES identities. Cite it, plus Elsholtz–Tao.

  **Worth stating explicitly:** at `E=0` the every-`q` version gives an ES-level statement, conditional on Dickson: no coordinate with reduced numerator up to `q^{3/2−ε}`.

## Fixes requested
1. **Wrong citation.** "rel. z81 B2_DUALITY C,L": `L` there is the rational-curve lemma. The law `d(P+Q)=d(P)d(Q)/d(O)` is the separate **Smooth-plane law** (B2_DUALITY line 215), proved relative to purity and the Brauer pairing. Fix the reference and carry that dependency into the §0 Label line.
2. **Triage mismatch.** It says BARRIER-BROAD, but the note proposes only FRONTIER §6-style placements beside z83 N and z82 A. Either retriage §§1–2 as BARRIER-SCOPED, or add the §3 entry and §4 checklist line that BROAD requires (§3 rigidity and the §4 prefix result are the plausible BROAD candidates).
3. **Typo:** "(a,b')=1 since (a,ltr)=1" should read `(a,ltr')=1`.
4. **Unclear justification:** "equals the first coordinate of (2) since x+x′=(MJ/n)x²/(x+y)" doesn't explain the step. Say instead that (2) is two conic reflections (`y`, then `x` with the roles swapped).
5. **Result line:** say "rational functions at integer specializations", not just "rational", and make clear the word obstruction is for the prime-root example only.
6. **Minor wording:** "at most one coordinate can vanish" for the W anchors at `R`; in fact none vanish.
7. **Scripts:**
   - delete the stray `# c=Mz?` comment in `transport.py`;
   - in `prefix.colors`, add a comment that only odd `i` are tested because even `i` are killed by Jacobi;
   - add headers to the data files saying how they were produced.
8. **Readability:** the prose is very compressed, with heavy repo-internal jargon (C-even, U₇, DivBox, "Law C"). Give each named object one defining clause.

I made no edits. The note's Review line points to `data/z84/xreview/REVIEW_CAP_TO_ZERO_R1_OPUS.md`, which doesn't exist yet; this review can be saved there.
</code-review>