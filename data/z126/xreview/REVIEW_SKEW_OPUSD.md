# REVIEW_SKEW_OPUSD — hostile cross-lab review of SKEW R2 §§9–11 (`5133bc4e0`)

Reviewer: Opus (Claude), independent of the Astra author. Object: `git show 5133bc4e0:notes/z126/SKEW.md`, diff
`e6d2313bc..5133bc4e0` (the note only; no script or data change in that range). Focus: §9 unseeded batch elimination,
§10 three-old obstruction, §11 synchronized pivots and their Type II / Type I exits. §§1–8 were not re-reviewed (Opus A–C).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. Every R2 deduction I checked holds, by hand and by an
independent exact engine. The fixes concern scope and wording. The main one: the §11 "exits to II and I" are correct,
but below 5000 they never fire where nothing else already does, and the Type I exit never fires in scope at all.

## 1. What was checked and how

**Independent engine** (written from scratch in a `mktemp -d` scratch dir; not the author's `scripts/z126_skew.py`).
It forms `G_u=[(1−4ub)/p,2u;−2b,p]` with `b` the centered inverse of `4u` and computes the reduced A/B word by
**right** peeling on the bottom row (the author peels from the left). Every word is checked by remultiplication. The
indices `c/(2d)` are read on the prefixes, and the one-occurrence elimination starts from ∅. ES certificates are checked
in `Fraction`, with the p-divisibility pattern asserted. Runs used `uv run --offline --no-project python -B`,
`ulimit -v ≤1.5 GB`, `timeout ≤88 s`, one process.

Coverage, all primes `p≡1 (4)`, `13≤p<5000` (328 primes) unless stated otherwise:

| claim | result |
|---|---|
| reflection `W_{−x}=−W_x`; reversal `W_{−b(x)}=` reversed list of `−b(z)`; first power `=f(x)=W_x[1]`; last power `=f(b(x))`; `χ(x)=∏_{z∈W_x}χ(z)` | all x, all primes: holds |
| unseeded elimination completes and is paired (`add[y]=x`) | holds (up to 98 batches) |
| `S=L₀=±Div(h)`, `W_z=(h/z)` | holds |
| batch 1: every list has length 3, with ends in S and the partner in the middle (so (2,2) from both ends) | holds |
| batch-1 negative ⇒ Type II | 296 primes have one; **every** batch-1 negative gave an explicit Type II certificate (Δ branch or color-swapped Δ′ branch with a singleton partner) |
| L₁ without negatives ⇒ batch-2 lists have length 3 or 5; the pair shapes are exactly fwd (1,1)/bwd (3,3), the reverse, or (3,3)/(3,3); length 5 ⇒ partner of length 5, with all four exterior powers dividing h | holds at all 32 such primes |
| three-old obstruction (both ends) under the hypothesis "L₁ without negatives" | holds; **it fails 4 times below 3000 without the hypothesis**, so the hypothesis is genuinely needed (the note claims it only under the hypothesis) |
| batch-2 length-3 negative ⇒ Type II | 460 instances, all with explicit certificates |
| (6), `tv<0`, `r<0⇒ε=−1`, `k≠0`, `m=Dk−r`, `q=4sk+U`, the two strict inequalities (7), `|q−4mc|=|U′+4kB|`, and §10.1 `f(z)=r` | all 6280 instances (W_x starting `s∈S, y∈L₁`, `x∉S∪L₁`, L₁ without negatives, p<2600): hold. Also `y∈L₁` with all powers negative ⇒ χ(y)=−1 (838 instances) |
| §10.2 exception `p=28N²+12N+1`, `x=7N`: powers `N,−1,−1,−1,−1`, first three entries `S,L₁,L₁`, 4th and 5th entries new | holds for **every** prime of the family with N≤30 (13 primes, up to 25561). 289 and 497 are composite. At all of them L₁ has negatives, so the exception never arises in scope there |
| §11 (9): `D=1−4st=1−4ST`, `A=1−4jl=1−4JL`, `B=−s−Dv=L+AW`, `C=−S−DV=l+Aw`, `p=AD+4BC`; `2|B|,2|C|>max(|A|,|D|)`; `BC>0`; y negative | all 136 length-5 negative instances (16 primes): hold |
| sign formula, after normalizing `B,C>0` | gives `4ν=±4` (odd) in all 136; no `A,D>0` case; the sign consequences for `s,S` resp. `l,L` hold |
| §11 tests output valid ES | every firing was certified (II: two denominators divisible by p; I: one) |
| examples | 1129: `x=385,y=380` are in batch 2, both negative, with the stated powers, lists and `(D,A,B,C)=(−3,5,11,26)`. The Type I solution `1/286+1/22022+1/956263=4/1129` is exact. 2521: `(A,D,B,C)=(9,−7,19,34)`; the four equalities all fail, as stated |

A lighter structural pass (batches 0–2 only, no certificates) over `5000≤p<8000` (170 primes): the first negative is
always born by batch 2 (161 in batch 1, 9 in batch 2). Batch-2 lists have length 3 or 5, and each of those 9 primes has a
length-3 negative.

**By hand**, line by line:
* §9: the closure argument ("no unmarked list entirely old"), monotonicity against the seeded run, and the
  two-entry rule. In the rule's inequality the residual is `4s(|t|−1)(2|j|−1)≥0` in both sign cases, so the claimed
  bounds `(4s∓2)(|j|−1)` are correct. Also the centering of `a+t` for `p≥13`, the no-preimage lemma, and the batch-1
  shape argument.
* §10.1: both cases in full, every sign subcase included. The `|u|=1, ρ=−1, c>0` branch is correct: `k>0`, `q<0`,
  `c≤n/2`, and n=1 is vacuous.
* §10.2: in full, through `r=−s=−N, t=−1, v=2, u=1, p=DU+4rs=28N²+12N+1, x=a−v+k=7N`.
* §10.3: the `N≥5` estimates (`|w|>p/9`, `|r₀|≤2`, `|4r₀w−p|>p/12`, `3≤|D₀|≤16`, `D₀w=pu₀−l₀`).
* §10 conclusion: lengths 3 and 5, pivot placement, partner length.
* §11: the Type II and Type I congruence arguments, `R|N²⇒u|N`, `pu+v₀=v₀(4R+1)`, and `p∤N`, `p∤k`.

**Not checked:** the internals of EISEN/TWIST/PERIOD. The step in §11 where §8 lifts `Ψ(e_s e_m⁻¹)=e_n e_S⁻¹` to
signed three-run words without wraps was checked only through its consequence (9) on 136 instances. Not checked
either: §§1–8 (already reviewed by A–C), the author's script, and anything at `p≥8000`. For 5000–8000 there are no
payment certificates, only the shape classification.

## 2. Findings

**F1 (form, §0 Result and §9 bullets).** "a first negative by layer 2 … forces Type II or simultaneous … (3,3) pivots
with all four outer lengths dividing (p−1)/4" is ambiguous twice over:
* "by layer 2" should read "if the first χ-negative index is born in batch ≤2 (unseeded numbering)". The disjunct is
  "every batch-2 negative is in a length-5 (3,3)/(3,3) pair".
* "outer lengths" collides with list lengths. Write "the four exterior **powers** of `G_x,G_y`".

**F2 (scope, §11 and §0 Triage/Result). Required.** "§11 couples both ends, with direct exits to II and I" reads as if
the exits matter. In scope below 5000 they never do:
* The 16 primes with length-5 first negatives are 229, 277, 1093, 1381, 1549, 1741, 2293, 2389, 2521, 2797, 3037, 3229,
  3361, 3613, 4261 and 4813.
* The Type II test (either exchange) fires only at 1741, 3037, 3613 and 4261, on one synchronized orbit each. All four
  primes already have a batch-2 length-3 negative, which pays.
* The Type I test **never fires in scope**. Its only example (1129) is outside the hypothesis, since L₁ has 4 negatives
  there. The note says this, but §0 does not.
* 277, 2293, 2797 and 3361 are of two-negative-diagonal type, which §11 does not decide.
* **2521 is the unique prime below 8000** whose batch 0–2 negatives are all synchronized length-5 pairs, i.e. where R2
  yields no exit. There both §11 tests fail.

Add this as a DATA sentence (with the coverage) to §11's Gap paragraph and qualify §0 accordingly: "conditional exits,
not observed to be decisive below 5000".

**F3 (form, §11 sign formula).** The displayed `4ν(C_x)` formula uses `sgn v=−sgn D` and `sgn w=sgn A`, and these hold
only after the reflection to `B,C>0`. Applied before normalizing, it returns even ν in 54 of 136 instances. Put
"(for `B,C>0`)" on the display.

**F4 (minor gap, §10.3).** "D₀δ+7l₀ has magnitude strictly between zero and p": the "nonzero" half is not argued.
Nonvanishing forces `7|D₀`, and with `D₀≡3 (4)` and `3≤|D₀|≤16` that leaves `D₀=7`. Then `l₀=−δ`, contradicting
`|l₀|≤2`. One clause fixes it.

**F5 (form, §9 "Order and lengths").** Two clarifications:
* Say explicitly that the unseeded batches are a combinatorial re-indexing of §7. The identification in §7 of one
  occurrence with the two-hull test and S-growth from `K_U` was proved with `1∈U`, where `e_1` is the tree edge. With
  an empty start, `e_1` counts as outside. §§9–11 use only the involution, old-letter closure, §8's position lemma and
  §7's lifting of length-two reductions, so nothing breaks. State that.
* Point out that §8's "Sharper gap" data at 2521 (16 seeded first negatives, some of shape (2,4)/(4,2)) concerns the
  seeded rounds. The unseeded batch 2 at 2521 has 8 negatives, all of length 5 with shape (3,3)/(3,3). Without this, a
  reader sees an apparent contradiction.

**F6 (bookkeeping, §0 Review).** Replace "R2 §§9–11: none" with a pointer to this file and its coverage.

**Optional (DATA/TARGET candidate).** Below 8000 the first negative is always born by batch 2. With R2 this gives an
exact reduction: Type II(p) holds unless the first negative is born after batch 2, or every batch-2 negative is
synchronized length-5. The only observed residual is 2521 (it also pays later via §7). "A negative by batch 2 always"
is a natural conjecture. It must pass FRONTIER §4 (F3: prime-only χ; F4: Type II only) before it is promoted, and the
range here is too small to call it EVIDENCE beyond DATA.

## 3. Labels, scope, triage

* The label "§§9–11 PROVED rel. §§1,7–8 and the period/word inputs" is **justified** after F4. §11's equations and its
  sign formula additionally depend on TWIST §3 and PERIOD §7 (arm weight). These are covered by "the same period/word
  inputs", but could be named.
* Scope lines are honest: no assertion that a negative occurs early, or that every synchronized case pays; no ES claim.
* The F1–F4 screen row is fine: χ is a prime character, the width-two runs give 4, and the exits are full II/I.
* Triage agreed: R2 is **NULL for uniform supply** plus a BARRIER-SCOPED / shape lemma (§§9–10), with DATA. The §11
  exits are METHOD-level, not observed to be decisive (F2). STATUS delta: none. A FRONTIER §6 line at most, merged with
  the §§7–8 line.

## 4. Required fixes, by location

1. §0 Result and §9 bullets: rewording (F1).
2. §11 Gap and §0 Triage/Result: in-scope effectiveness DATA (F2).
3. §11 sign display: "(for B,C>0)" (F3).
4. §10.3: the nonvanishing clause (F4).
5. §9 "Order and lengths": the re-indexing remark and the 2521 cross-reference (F5).
6. §0 Review line (F6).
