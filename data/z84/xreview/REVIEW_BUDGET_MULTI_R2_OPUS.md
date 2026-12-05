<code-review reviewer="anthropic/claude-opus-5-5" mode="smart" since="main">
A separate reviewer subagent was asked to review the changes in `git log main..`. Its request and review follow.

Request: review changes since main carefully (both form and substance) - analyze, critique, debate and challenge

Additionally (this augments, and must not weaken or replace, the baseline review above): Hostile cross-lab Claude Opus R2 review of notes/z84/BUDGET_MULTI.md §§6–8 and scripts/z84_budget_multi_{distinct,distceiling,r2examples}.py. R1 was accepted; focus on the new commit f1e6f6d6d. Check every R2 proof incl DS-H/DGMS and tiny classification, slope, hard all-window falsifier, norm supply and ternary rank, one-anchor sieve and Dickson superpolynomial every-q prefix (digit measure, elimination, admissibility), F1–F4, GRH scope. Replay short R2 checks only (ulimit -v 6000000, timeout <= 15 min).

Commit log:
commit f1e6f6d6d680fb24d4d275b2d6ca36b81227b777
Author: Petr Baudis <pasky@ucw.cz>
Date:   Sat Dec 5 01:35:19 2026 +0100

    z84 R2: distinct-coset slope, all-window countertest and superpolynomial sparse prefix

 data/z84/budget_multi/r2-distceiling.txt | 23 +++++++++
 data/z84/budget_multi/r2-distinct.txt    | 52 +++++++++++++++++++
 data/z84/budget_multi/r2-examples.txt    |  6 +++
 notes/z84/BUDGET_MULTI.md                | 74 +++++++++++++++++++++++++--
 scripts/z84_budget_multi_distceiling.py  | 85 ++++++++++++++++++++++++++++++++
 scripts/z84_budget_multi_distinct.py     | 59 ++++++++++++++++++++++
 scripts/z84_budget_multi_r2examples.py   | 72 +++++++++++++++++++++++++++
 7 files changed, 368 insertions(+), 3 deletions(-)

commit 908bad571c194337958330358989dfbf028486f2
Author: Petr Baudis <pasky@ucw.cz>
Date:   Sat Dec 5 01:13:15 2026 +0100

    z84: archive Opus R1 and clarify budget scopes, triage and certificate margins

 data/z84/xreview/REVIEW_BUDGET_MULTI_R1_OPUS.md | 143 ++++++++++++++++++++++++
 notes/z84/BUDGET_MULTI.md                       |  39 ++++---
 2 files changed, 165 insertions(+), 17 deletions(-)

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
**Verdict: accept with minor fixes.** I found no mathematical error in R2 (commit `f1e6f6d6d`, §§6–8 and the three scripts). The fixes below are about form and scope, plus one item to verify (FHRSS). §§1–5 were accepted in R1 and I didn't re-audit them.

## Replays (ulimit -v 6000000, each well under 15 min)
- **The three R2 scripts:** `distinct`, `distceiling` and `r2examples` reproduce `r2-distinct.txt`, `r2-distceiling.txt` and `r2-examples.txt` byte for byte. Longest was distceiling (9 s, 330 MB).
- **Theorem D values, my own code:** I brute-forced all the small kernels from scratch: C3…C15, C3², C5² (>5), every even group of order up to 8, C10 and C2×C6. I also checked C17, C19 and C23 against ⌈n²/2⌉≥r. Everything matches. Aside: the same formula also holds at C21, C25 and C27, which the note deliberately does not claim.
- **All-window falsifier at 3153419441929:**
  - I redid all 15 literal-size survivors independently: SymPy factorisation, my own enumeration of subgroups H⊆B, and a deterministic exhaustive search for bad lists. Every subgroup has a bad list, so zero windows fire.
  - The coarse filter (36 candidates) matches a recomputation on every k<20000 plus 3000 random k up to 2,623,123: 0 mismatches.
- **255 example:** p is prime and in Mordell class 169. F=u²+15, and the identity 4/p = 1/x + … holds with A=347, C=8·43·317. The five marked primes are χ-negative and fall in five distinct H-cosets; 43 is the ψ-negative one.
- **Theorem F case analysis:** I brute-forced one-anchor hits, using symbolic prime tails R_k, over every negative digit mod q^J for (q,Y) = (11,120), (13,160), (19,300). No hit fell outside the predicted conditions.
- **DGMS:** I checked the statement against arXiv math/0612045 Thm 1.5, |Σ(A)| ≥ |H| + |A∖H|²/64, with Σ including the empty sum. It applies as used, under either convention.

## Proofs checked and found sound
- **Theorem D, prime cyclic case:** restricted j-sums and (j+1)-sums must be disjoint in a miss. The DS–H middle sizes v²+1, v² (and v(v+1)+1 twice) give exactly ⌈n²/2⌉≥r. The odd-integer example 1,−1,3,−3,… is sharp.
- **Theorem D, other cases:** even order gives m/2+1 with a 3-term hit. Odd order gives ≤⌊8√m⌋+1, because a negative letter in the stabilizer would put t in it. C3^r gives 2r+1.
- **Tiny classification and minimum subgroup size:** the rank and divisibility case split is correct.
- **General-position refinement:** the Kneser index ≤ D step is correct, as is the requirement b=2d with d odd.
- **Theorem E lower side:** the repeated-probe argument gives |B| ≫ q^{1−2a−o(1)}. The upper side (BV/Maynard choice of q, then balanced ternary, then D on the odd kernel of size ≍q^{2a}) is right. The slope η+2a=1 is correct for 0≤a≤½.
- **Hard all-window falsifier:** the union bound C(n,2)|B|/v + ((3ⁿ−(−1)ⁿ)/4)|B|/v is valid, and one random list serves every H⊆B at once.
- **255 supply and rescue:** χ and ψ are independent and trivial on ⟨2⟩. With the 4+4 coset split, 43 plus the four ψ-positive cosets gives 5 > m/2. The sieve saving is log^{1/16}.
- **Ternary rank:** primes 7 mod 72 plus one prime 23 mod 24 give exactly r C3-components. The map is onto, and the kernel is the all-ones line, so the hit has length r+1.
- **Short witness:** I checked μ≍log T, the upper Bonferroni with error e_{j+1} ≤ μ^{j+1}/(j+1)!, and the T^{O(j)} remainder. The 8-split transport is correct.
- **Theorem F:**
  - The tail residues in all three q∤k cases are right.
  - In the q|k case: case (a) costs O(log Y) digits mod z. In case (b) the four (c,d) eliminations are correct, including cd ≤ 8tz, b ≤ 2t ⇒ UW ≤ 3z, and W ≤ 3z/t.
  - The digit charge is Y^{O(1/loglogY)}·q^{−1/3}.
  - Dickson admissibility holds, and the planted k₀ is harmless.
- **GRH clause:** correctly limited to a scope remark.

## Required fixes (form and scope)
1. **§0 header:**
   - The Result line now lists only R2 results; restore the R1 headline (Thm A, Thm C, the 91 rescue).
   - The Triage line and "Proposed FRONTIER edits" weren't updated. Add Theorem E's prime-window slope η+2a<1 for distinct cosets, next to Thm C. Add a FRONTIER §6 line for F.
   - Label: FHRSS is now also used for the 255 locus and the ternary-rank extension (not only "the 91 supply"); Dirichlet is also used.
2. **FHRSS hypotheses (to verify):**
   - The 255 and ternary-rank parts need FHRSS 1.1(2) to count **primitive** representations. Without that, an inert l² with χ(l)=+1 would break the ψ-positivity of the seed.
   - They also need it to allow arbitrary fixed congruences on p, including exact powers at fresh primes.
   - Please quote the exact hypotheses. Also explain or drop "multiplier B0 square": §2 used B=32, which is not a square.
3. **255 example vs. locus:** the example has p ≡ 8 mod 119, not 1 mod 119; it only forces squares at 7 and 17. Either say it is a certificate outside the stated locus, or change "Require p=1 mod 119" to "square at 7 and 17".
4. **Theorem E seed hypothesis:** state that H is paid (B = H·B″). The very next paragraph allows non-invariant H⊆B, so readers may conflate them. Optional strengthening: running the probe argument directly in G gives v ≪ (h·n + |B|·n²)τ with h ≤ |B|. That yields the same |B| ≫ q^{1−2a−o(1)} even for non-invariant seeds.
5. **Small items:**
   - "unrestricted 2/3 or 3/4 exponents" needs citations.
   - The `distceiling.py` docstring says "every actual hit … explicitly checked", but the rule never fires.
   - The side-branch citations (`side-agent/z84-word-sign`, `side-agent/z84-cap-to`) are fragile; pin commit hashes or merge first.
   - Theorem F is asymptotic with no explicit q₀; at q=13, Y=160 every negative digit is excluded, which is expected for small q.

## Scope
The new material does not reach ES positivity anywhere. The density line is for a universal letter test, F is superpolynomial in the least nonresidue (not in p), and every statement is scoped correctly as a barrier or an almost-all result. STATUS delta: none — I agree.
</code-review>