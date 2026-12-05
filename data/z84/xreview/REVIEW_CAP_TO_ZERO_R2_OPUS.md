<code-review reviewer="anthropic/claude-opus-5-5" mode="smart" since="main">
A separate reviewer subagent was asked to review the changes in `git log main..`. Its request and review follow.

Request: review changes since main carefully (both form and substance) - analyze, critique, debate and challenge

Additionally (this augments, and must not weaken or replace, the baseline review above): Hostile cross-lab Claude Opus Round 2 review of notes/z84/CAP_TO_ZERO.md and scripts/z84_cap_to_zero_*. Focus on R2 §§6–9, all quantifiers of the synchronized cap bound at U=log q, relative Lean-GRH/source scope, conditional Fourier lift, planted parity, orbit constructors, E=0 and unconditional simultaneous sieve. Check every proof step and literature/priority, F1–F4, replay key scripts (<=15 min per replay), identify any gap. R1 review already archived.

Commit log:
commit 496afcdee07444af35cd8e5ca420a2bfb7ad52b7
Author: Petr Baudis <pasky@ucw.cz>
Date:   Sat Dec 5 01:57:45 2026 +0100

    z84 cap R2: transport the synchronized bound to log of the least nonresidue; connect rational classes and sieve both forced faces

 data/z84/cap_to_zero/orbits.txt   | 45 +++++++++++++++++++
 data/z84/cap_to_zero/paid.txt     |  7 +++
 notes/z84/CAP_TO_ZERO.md          | 95 +++++++++++++++++++++++++++++++++++++++
 scripts/z84_cap_to_zero_orbits.py | 70 +++++++++++++++++++++++++++++
 scripts/z84_cap_to_zero_paid.py   | 75 +++++++++++++++++++++++++++++++
 5 files changed, 292 insertions(+)

commit 294ef05604f2814ee91b2618559a01841e2befb7
Author: Petr Baudis <pasky@ucw.cz>
Date:   Sat Dec 5 01:06:25 2026 +0100

    z84 cap R1: archive Opus audit, clarify pencil and prefix claims, label replays

 data/z84/cap_to_zero/boxes.txt                 |  1 +
 data/z84/cap_to_zero/chords.txt                |  1 +
 data/z84/cap_to_zero/prefix.txt                |  1 +
 data/z84/cap_to_zero/transport.txt             |  1 +
 data/z84/xreview/REVIEW_CAP_TO_ZERO_R1_OPUS.md | 93 ++++++++++++++++++++++++++
 notes/z84/CAP_TO_ZERO.md                       | 28 ++++----
 scripts/z84_cap_to_zero_boxes.py               |  1 +
 scripts/z84_cap_to_zero_chords.py              |  1 +
 scripts/z84_cap_to_zero_prefix.py              |  2 +
 scripts/z84_cap_to_zero_transport.py           |  6 +-
 10 files changed, 120 insertions(+), 15 deletions(-)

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
**Verdict: accept with minor fixes.** §§6–8 contain no mathematical error that I could find. Every proof step in R2 checks out under the quantifiers the note states. All six replays match the committed data byte for byte, and nothing in the note claims ES. What needs fixing is one label that skips the repository's labelling gate, missing attribution and citations, and one replay that tests less than §9 implies.

## Replays (each well under 15 min)
- **Script replays:** `orbits`, `paid`, `chords`, `boxes`, `transport` and `prefix` all run in 0.4–1.6 s, under 56 MB each.
- **My own symbolic checks (sympy):**
  - the normalized surface `abc=a+b+c+2` and the formula `1+c=(a+1)(b+1)/(ab−1)`;
  - the bridge point `(w/b₀, b₀, v/b₀)` lies on the surface;
  - the chord parameter `t` for a chosen first coordinate `X`;
  - the share pivot preserves the equation;
  - the pivot class: `D·c·a = ((Dk²+1)/(2k))²`, which is a square, so the new class is `[d]`.

## §6 synchronized bound at `U=log q`: verified step by step
- **Quantifiers.** The bound means: for every `c>0` there is `q₀(c)` such that every hard prime `p` whose least nonresidue `q` is at least `q₀(c)` satisfies it. It holds uniformly in `p`, because the only `p`-dependent constraints are `b≠p` and the targets `−p/q`.
- **Scales.**
  - With `W=L³`: `log W=3 log U`, so the factor 3 disappears into `o(·)` because `c` is arbitrary.
  - `log j ≤ 3 log L ≤ .00011·log Y`.
  - The large-sieve exponent is about `2−2(.503−.00011)≈.994`, below `.999`, while the candidate count is `V^.9998`.
  - The mixed-conductor sum: with `b²≤V₂^{.00002}` it is `≪ V₂^{−.00078·j}`, which is `o(1)`.
  - `log(b²D) ≈ 1.44·B·L² < W`, and `W` is much smaller than `P`.
- **Signs.**
  - At the switch prime `b`: `η(−p/q)=(b/q)`, which fixes the parity `ν` exactly as stated.
  - `(G/q)=−(b/q)=(−1/q)`, so `−1/G` is a square mod `q`.
  - At each `t|S`: `(G/t)=(K/t)(b/t)=−1`, so raising to `h` gives `−1` by Euler's criterion.
  - The mod-8 toggle works because `qτ^ν≡3 (4)` always, and `u≡5τ` lies in `{3,7}`.
- **Two-lift trick.** At least `(.45P/j)^j > b^{1.003}` products, all below `b²`, so two collide mod `b` but are distinct mod `b²`. The lift `z` mod `b²` is obtained by pigeonhole, with no Fourier analysis at conductor `b²`. The joint probability with the `D` digit only needs characters with a nonprincipal `D` part, and those have good primitive inducers by construction. This is correct.
- **Exponent legality.** Every exponent is at most `3h` and has the parity of the prime's valuation in `K`. The prime `b` gets exponent 0 because `b∥K`. So the cap is at most `⌈3h/2⌉`.
- **The `(b/p)=−1` branch** is exactly the hypothesis set of z81 Lemma I with `s=b`.
- **One worry that resolves:** `v_i≠p` is never stated, but it is automatic, since `v_i≡3 (4)` and `p≡1 (8)`. Say so.
- **Significance (my challenge).** In the worst case nothing changes, since Burgess allows `q` up to about `p^{.152}`; for bounded `q`, z81 P already applies. The real content is an unconditional pointwise bound in terms of `q`. Under GRH, `q≪log²p`, so §6 implies z81's `U=log₂p` clause at primes. That is worth stating in the STATUS delta.

## §6 short-window trade
The arithmetic is correct in both cases (`q≡1` and `q≡3 mod 4`):
- membership of `−1/G` follows from the odd-power argument;
- the cube has `N` distinct residues below `q`;
- the Cayley-graph diameter is less than `3|H|/N`, and translating to nonnegative exponents is valid;
- both regimes check out (`π(y)≥A+39`; `c₀` small absorbs `3·log(1/c₀)`).

**Attribution gap.** The two-prime switch is z83 T verbatim: `b₁,b₂`, the prime `s<q`, the `(+,−)` signs, the `b₂²` 2-primary fit and the GRH donors up to `(log q)^6`. Credit it explicitly. What is new is the planted cube and diameter bound. It improves z83 T's GRH cap `q·(log q)^{O(1)}` to `q/(log q)^A`, and the `q≡3 (4)` cap `(q−3)/4`.

## §7 rational orbits
- **Invariance:** `(R_x−h)(R_y−h)` is preserved and the class is `[w−1]`.
- **Sufficiency:** `w−1≥3` because `c≤2` and `a,b≥c`.
- **Class change:** the conic parametrization is correct, and the moves stay positive throughout.

All correct. The squareclass classification is natural for a rational cubic surface with Vieta-type moves, so METHOD-CX triage is right. The Result line should name the move set.

## §8
- **The `E=0` corollary** matches §4 with three colours: `Y^{2/3}q^{o(1)}=o(q)` at `q^{3/2−ε}`, and the averaged version also checks.
- **The unconditional two-face theorem:**
  - The forced list is right: `v_q(m)` odd and `m≤Dq<q²` force `m=kq` with `k≡1 (4)`.
  - Every prime of `F_k` is a square mod `q`: `l|F_k` iff `l|k−1`, because `a≡−1 mod l`; and `(2/q)=1` because `q≡7 (8)`.
  - Constant tail exponents reduce to `p^i·(square)`, with `i=0` killed.
  - Nonconstant exponents are handled by the largest-prime switch.
  - The pairwise determinants include `1−kk'q²`, which is at most `D²q²<Y`.
  - The static-face expectation is `≪ q^{−1+o(1)} + (log Y)^{O(1)}/q`, using Cauchy and Shiu (modulus `q≪(qK)^{.51}`).

All correct.

## Required and recommended fixes
1. **Label gate (required).** The trade is labelled "PROVED rel. Dirichlet GRH" in both the Label line and the §6 heading. Main `STATUS.md` still writes CONDITIONAL on Dirichlet GRH; the LIT_SCOUT relabel is only a proposal, and upgrades go through the export (AGENTS §5). Use "CONDITIONAL on Dirichlet GRH (Lean-checked per LIT_SCOUT §2, relabel pending)". The scope itself is fine: only Dirichlet characters are used, including LLS's AP bound.
2. **Cite z83 T** as the source of the trade's switch (above).
3. **Full citations** for:
   - Lamzouri–Li–Soundararajan (Math. Comp. 2015), cited only as "LLS";
   - Shiu (Crelle 1980);
   - Thorner–Zaman (cited as "TZ") and Brun–Titchmarsh (cited as "BT").

   Also define `e*(p)` and "hard prime" in the note.
4. **STATUS delta.** Add:
   - "ineffective";
   - "hard primes";
   - "unrestricted root" (it is composite in the `(b/p)=+1` branch, so this is not the prime-power row);
   - "bounded `q` via z81 P";
   - the GRH-subsumption remark from the §6 significance point.
5. **`paid.py` diameter check is vacuous.** Both packets have `|H|=|ball|` (54/54 and 168/168), so the assertion is trivially true. Either add a case where the diameter exceeds 1, or rewrite §9 so it claims only the residue and denominator identities. The script also needs sympy; put `--with sympy` in the replay command.
6. **§8 Label** should name its dependence on the BUDGET_MULTI §1.2 sieve framework, which exists only on main.
7. **Wording in §8:** "every sufficiently large least nonresidue `q`" should read "every sufficiently large prime `q`".
8. **Dangling pointers.**
   - `GEOM_LATTICE@0e7bf0513` exists only on `side-agent/z84-geom-lattice`. Replay does not depend on it, because the data is hard-coded in the script.
   - `main:notes/z84/LIT_SCOUT.md` and BUDGET_MULTI are absent on this branch.

   Merge main before export; `git diff main..` currently shows unrelated main-side files as deletions.
9. **Missing screening line.** Add a one-line FRONTIER §4 checklist assessment for §§6–8; R2 gives only the F1–F4 table.
</code-review>