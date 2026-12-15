# REVIEW_REFINE_OPUS — hostile cross-lab review of `notes/z108/REFINE.md` and `scripts/z108_refine.lean` @2fdf63b92 (Astra)

Reviewer: Claude Opus (author lab: GPT). Scope: every claimed deduction in REFINE §§1–4, the Lean statement, the
external hypotheses (Hu hexagon:2612.02171v1 Thm 1.1 and Thm 2.2, from `D/news/h2171.txt`), checked for scope and matching only,
plus internal priority. **Not covered:** the correctness of Hu's proofs or of OAI26 Thm A. Lean was not re-run here: `lake` is not
on PATH in this shell, and the worktrees have no Lean caches. The user reports a clean run of the exact committed file in main.
Replay: `data/z108/xreview/refine_replay_opus.py` → `refine_replay_opus.txt`, exact rationals, under 1 s, all checks 0 failures.

**Overall verdict: ACCEPT the mathematics (no error found). Triage and pointer fixes are MUST.** No ES claim; nothing CLAIMED.

## Verdict by claim

| Claim | Verdict |
|---|---|
| §1 `T>0`; `L=D/gcd(D,m x₁…m x_k)`; at `m=4,k=2`, odd D prime to n: `L=1 ⟺ D∣gcd(x,y)` ⟺ CAP_TO_ES A "clears all primes of D" | **Correct.** Also `v_s(L)=max(0,b−a)`, which is exactly A's orbit minimum, so "measure exactly" is right. The 3361 packet has `D=3∣870,100830`, so `L=1`, and per CAP_TO_ES it misses the integral orbits. Replayed. |
| §2 `b_i` integral ⟺ `L∣H` | **PROVED.** `T≡mZ (mod D)` and `(Z,D)=1` give `D∣H x_i T ∀i ⟺ D∣H m gcd(x)`. Brute check: 322k (H, packet) pairs, 0 failures. |
| §2 identity (2), rank one, converse/injectivity | **PROVED.** `Σ1/(Hnx_i)=T/(Hn²Z)` and `Σ1/b_i=D/(HnZ)` sum to `m/(Hn²)`. The converse recovers `D/Z=HnΣ1/b_i`, and the ratio `b_i/x_i=HT/D` forces `L∣H`. Replayed. |
| Lean `ES.Refine.split` | **Statement matches (2)** at k=2 with H:=L over ℚ, including `T>0`, `b,c>0`, cross product and the recovery identity. It makes no integrality claim, as disclosed. **Caveat:** `D/lean.log` (16:34:15) shows `dsimp made no progress` plus `sorryAx`. It is stale: it predates the committed file (16:34:50, identical to `es-z108/scripts`). I rely on the user's clean run. |
| Cor. (CONDITIONAL on Hu Thm 1.1, j=2k): packets with `L∣H` number `≪(nH)^ε`; B overflows give `B(nH)^ε`; all `L=1` give `n^{o(1)}` | **Correct deduction.** Hu counts sorted tuples over all `m≤kN` with `N=Hn²`. An ordered tuple costs `(2k)!`. Hu permits non-coprime m, and every m is automatically `≤kN`. The B version uses H:=L for each L. No height bound is needed. |
| "includes all linked squarefree D (m=4,k=2,(D,2n)=1)" | **Correct**, via the CAP_TO_ES Cor. after Thm A (`v_s(x)=v_s(y)≥1=b`). Replayed: 3177 packets, 0 violations. |
| `D=r²`, L=1 ⟺ `r²∣gcd(x,y)` (r odd) | **Correct**: it is `D∣gcd(x,y)`. |
| Sharpness family (p≡1 (24), `x=(p+3)/4`, `y=(px+d)/3`, `D=d`) | **PROVED.** It checks out: `3y−px=d`, `gcd(d,pxy)=1`, `L=d`, unlinked. The count uses PNT mod 6 minus `≤4/δ` primes dividing px. 659 instances replayed. *Minor:* only `p≡1 (12)` is used (p=13 works). The family is a cousin of the CAP_TO_ES §6 unlinked identity, which should be cited. |
| §3 HJ: `A/n=Σ1/(Q_{i−1}Q_i)`; count of A with `r(n/A)≤r` is `≪n^ε` under Hu 1.1; length 3 = interior `tuv−u−v=n` | **Correct.** Determinant 1, `Q_i` increasing, injective in A. It matches DEDEKIND_ES Lemma 1.1 (middle entry t). Replayed n<150, and the length-3 count equals the `E(n)` count for n<120. |
| §3 regular CF under Hu Thm 2.2 | **Correct.** The alternating terms have consecutive ratio `Q_{i−1}/Q_{i+1}≤1/2`, including `b₁=1`, so no nonempty subsum vanishes and `t∈U_j(ℚ)`. The heights satisfy `h≤3log n`, with denominators dividing n, so Thm 2.2 applies with H=n, S={p∣n}, A=3, B=1. The multiplicity is at most `τ(A b₁)≤τ-bound`. Replayed n<80 by exhaustive subsums. |
| §4 F1–F4, "B2 untouched" | Adequate and honest. Upper counts say nothing about existence. |

## Dependencies not covered by the note's labels
* The chain is **Hu Thm 1.1/2.2 ⇐ Hu's own unrefereed, AI-generated argument** (Hu states "has not independently verified the proof in full", p. 4) **⇐ OAI26 Thm A (K=ℚ, r=1)**, which is unrefereed and has a kernel-replayed Lean statement. The §0 label "on Hu's stated estimates" is accurate, but it should name this chain.
* There is one internal audit of Hu (`notes/z108/HU.md`, commit 2463455e6, Claude, author side). Its cross-lab review is still owed.

## MUST fixes
1. **Triage: HEADLINE → at most RECORD-conditional "cross-review owed", preferably FRONTIER-only.** These are *upper counts*, conditional on an unrefereed chain, for a relaxation's solution set. The STATUS test fails: a reader of STATUS alone is not misled without it. Proposed STATUS delta: none on its own. If the Hu clause enters §1B "Upper side", append at most "(same hypothesis: all `L=1` locally clearable packets, and all A with HJ length ≤ r, number `n^{o(1)}`; `notes/z108/REFINE.md`)". The FRONTIER §6/§7 line should sit beside CAP_TO_ES Thm D: "Theorem D's quartic ceiling becomes a subpower *count* of the clearable stratum, conditional on Hu".
2. **Dangling pointers.** "`HU.md` and `FIBRE.md`" have no path. `notes/z108/HU.md` exists only on sibling commit 2463455e6, and no `notes/z108/FIBRE.md` exists in any ref. Use full paths, or remove FIBRE.
3. **§0 label: name the full chain** (Hu Thm 1.1 / 2.2 ⇐ OAI26 Thm A, both unrefereed, Hu self-declared not fully verified). Add "constants ineffective" too.

## Optional
* The sharpness family needs only `p≡1 (12)`; cite CAP_TO_ES §6 for the elementary unlinked identity.
* Replace or refresh the stale `D/lean.log` so that it does not record `sorryAx` for this file.
* Prior art: I found no prior subpower counts for bounded HJ or regular CF length. The external search was not exhaustive, and the note makes no priority claim, so nothing is owed.
