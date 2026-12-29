# REVIEW — z129 RELAY at `397dfcfb6` (independent hostile cross-lab review, Opus)

Object: `git show 397dfcfb6:notes/z129/RELAY.md`. The diff `adb193adb..397dfcfb6` touches only this note: it adds §§6–7, the §6/§7 Result lines in §0, a new triage and STATUS delta, and one scope sentence in §4. The lane added no scripts or data. Author: Astra lane. Reviewer: Claude Opus. I made no changes to the work.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§6–7 or in their interfaces with §§4–5. Every local algebraic claim I tested by replay held up, as did the full local-liftability classification, including zero and nonunit coordinates, and the K-count/cost bound of §7. All required fixes concern form, labels and scope wording. **Triage: RECORD (STATUS §1D), cross-review owed → this is the one other-lab review; priority search still owed.** No CLAIMED proof of ES; nothing here bears on ES existence at any given p.

## 1. What I checked, line by line

### 1.1 The identity (5) and the encoding of columns (§4 interface)
* From `C m = pj+d` and `m = 4Gdj−1` we get `4GdCj = pj+C+d`, which is exactly `4/p = 1/(GdC)+1/(pGdj)+1/(pGCj)`. ✓ Integrality of C is equivalent to `m | p+4Gd²`, by multiplying by the invertible `4Gd` mod m. ✓ `k=(p+4Gd²)/m ≡ −p (4)` and `x=(p+k)/4`, both valid for every odd p. ✓ Sorting: `k<p` because `m>Z`, so `x<p/2<y`, and `y<z ⟺ d<C`. ✓
* Valuations with `G=Ag, d=Da, B‖C, J‖j`: `ord x = A+D+B`, `ord y = A+D+J`, `ord z = A+B+J`. Putting the minimum in A and the excess in the owner of the top pair reproduces every admissible column. Only one owner is nontrivial per prime. ✓ At 2, "exactly twice" is necessary: three equal valuations e give a sum of valuation −e, never 2. ✓
* §4 local tests: in §4, m is automatically a unit at P because s and r are. The g restriction `p+4Gd²≢0 (l)` at `l|B` is therefore needed only for positivity of mass, not for correctness. ✓ At 3, where `3∤ADBJ`, the forbidden j classes `0`, `−d/p` and `1/(4Gd)` coincide pairwise exactly when `p+4Gd²≡0 (3)`. ✓

### 1.2 §6.1 local prescriptions (top priority)
Hand-checked:
* `g_*a c_* = X`, `g_*a v_* = Y₁`, `g_*c_*v_* = Z₁`.
* `m_* = 4ADJY₁−1 = 4Ag_*dJv_*−1`.
* (10) follows from (8): `m_*Bc_*−pJv_*−d = aZ₁(4ADBJ−B/Y₁−pJ/X−D/Z₁)`. ✓
* Regular case with `b>0`: the j formula solves `pj+d ≡ (4Gdj−1)Bc_*`. Its denominator `p−4GdBc_*` is a unit, and by (10) it agrees with `Jv_*` mod `l^t`. ✓
* Singular case: the first congruence of (11) is exactly `pj+d ≡ wBc_*` with `j=(w+1)/(4Gd)`. Reduced mod `l^t`, (10) turns it into `g≡g_*`. It is equivalent to `p+4Gd² ≡ m(4GdBc_*−p)`. This supplies `n | p+4Gd²`, and then `C=(p+k)/(4Gd) ≡ Bc_*` mod `l^{b+t}`. ✓
* Count of w: `l^{b+i}`, or `(1−1/l)l^{b+i}` when `i=t`. ✓

**Replay (l-adic simulation, exact `Fraction` arithmetic).** Each trial draws a random request: l∈{2,3,5,7}, t≤3, and a random column (γ≤2, owner D/B/J, excess ≤2, forced ≥1 at 2). It draws random units satisfying (8) mod `l^t`. It then applies the note's prescriptions literally (g class, j class or w and the m lift, with random higher digits) and checks five things:
* the exact identity `4/p=1/x+1/y+1/z`;
* `ord m = i`;
* l-integrality of C;
* the exact valuations of x, y, z;
* all three normalized unit residues mod `l^t`.

Run 1 (all columns) gave 53,487 regular and 2,520 singular trials (1,126 with `i=t`), 0 failures. Run 2 (owner B, l∤A, l∈{3,5,7}, so singular with `b>0`) gave 41,676 regular and 18,324 singular trials (8,116 with `i=t`), 0 failures. I also confirmed the asserted `g≡g_* mod l^t` in every singular trial.

### 1.3 §6.2 mean, disjointness and transfer
* Mass accounting at a positive-depth prime: g contributes `1/l^t` (regular), or `l^{b+i}` w-classes at `1/l^{b+t+i}` each (singular). r contributes `1/l^{b+f+t}`. The total is `1/l^{e+2t}` relative to the §4 baseline, which gives (12) `L³/(ADBJT²)`. ✓ The note correctly refrains from charging n twice.
* Disjointness at r: recover `4Gd²<r` by size, divide by `4AD²`, and take the squarefree part, which is g because `(g,a)=1`. This gives a, then s (since `s<4Gd`), then m, j and the triple. That determines the alternative, hence n and `s₀`. ✓ This holds with a not squarefree.
* Periods: they divide `s₀PBJT²`, which is `Z^{o(1)}`. The transfer error is `Z^{O(J)}/H`, and `LJ = U^{1−η}`. ✓
* Moment ratio: `Λ_max/b` is polylog both with and without the factor K. ✓ The α′/η′ bookkeeping in §7 keeps the exponent `(3−α)/4−η` exactly. ✓

### 1.4 §7 local liftability, zeros and sorted slots (top priority)
The note's characterization, restated in valuation form, is the following. "Liftable" means some lift of the residues to `ℤ_l∖{0}` solves the l-adic equation. A residue triple mod `l^u` is liftable iff one of these holds:
* (a) it has at least two zero coordinates;
* (b) it has no zero, its maximum valuation e occurs at least twice (exactly twice at 2), and `ord(4/p−Σ1/ρ_i) ≥ u−2e`. This is equivalent to (8) mod `l^{t′}`, since the scaling `pADBJ` has valuation e.

A single zero is never liftable. I derived this independently and also hand-checked the sufficiency arguments for the two-zero and all-zero cases.

**Replay (brute force over l-adic lifts versus the predicate).** I enumerated `x,y` mod `l^N`, solved z exactly, reduced mod `l^u`, and symmetrized. Pairs (l,u): (2,1–4), (3,1–2), (5,1), (7,1), each with 3–4 values of p; N≈3u, which suffices because a perturbation moves z by `≥ N−2u` digits. The sets agree exactly in all 28 cases, for example 10/27 mod 3, 90/729 mod 9 and 256/4096 mod 16. The note's example `(0,3,3) mod 9` is not liftable, but it solves the cleared congruence. ✓

**Replay of the K-count and cost.** For every liftable non-all-zero target in (l,u) ∈ {(2,1–3), (3,1–3), (5,1–2), (7,1)}, with p∈{3,5,7,11,13} coprime to l (6,925 targets):
* I built the note's column, A/D/B/J and depth `t=u−γ`;
* I enumerated all unit triples mod `l^t` that satisfy (8) and induce the target.

The count equals the note's `K = l^{t−t′}` (`t′>0`) or `φ(l^t)` (`t′=0`) in all cases. `ADBJT²/K ≤ l^{2u−γ}(1−1/l)^{−[t′=0]}` held in every case, so `≤ M²·M/φ(M)` overall. ✓ All-zero columns cost `l^u` (odd l) or `2^{u+1}`, both `≤ l^{2u}`. ✓

### 1.5 Sharpness and labels of inputs
* "ET Thm 1.1" is the average `Σ_{p≤N} f(p) ≪ N log²N loglogN`, confirmed against `sources/lit2026/audit-elsholtz-tao-1107.1010.txt`. Markov on a dyad gives `f(p) ≤ V^{3+ε/4}` off `o(π(X))`. ✓
* §5/§7 upper side: there are `≥(l−1)(l−2)` unit triples mod a prime l, and they are liftable by Hensel. This needs no SCARCITY. ✓
* The §4 upper side does use SCARCITY §2 (z80 EXTREME). I did not re-review that input.
* Discarding `p≤Z^100` is negligible even for the interval `[1,H]`, because `(1+α)/4<1`. ✓

### 1.6 Empirical sanity check (falsifier, not evidence for asymptotics)
I enumerated all Type II solutions with x least for four primes near 2·10⁵: there are 32–101 of them. Every attained residue triple mod M≤18 passed the liftability predicate, so the necessity side survives. The least missed modulus is only 3–4, against `(log p)^{3/2}≈43`. This does not contradict the claim, which is an exponent-only statement with log-power losses and ineffective constants. It shows, however, that the result has **no numerical content at accessible p**. STATUS wording should not suggest otherwise.

## 2. Not checked (pinned coverage)
* §§1–3: I read and spot-checked them: the BV/BT error chain, the Mertens product including `δ₂=1/2`, and the moment/transfer scale. I did not re-derive:
  * the adaptive continuation of §3 (enlarged list, `1[A_i]` conditioning);
  * the CHARGE §3 minimality interface;
  * the F1–F4 screens.
* SCARCITY §2 and z80 EXTREME (used only for the §4 upper bound).
* External priority: I did no literature search. In particular I did not check the Mordell/Yamamoto modular-identity literature or local–global statistics of ES residues.
* §5 in isolation, beyond its use as the upper side and its consistency with §7.

## 3. Required fixes (by location)
1. **§0 form.** Give §5, §6 and §7 explicit Label lines. Supply: PROVED rel. BV, BT, Mertens, divisor bound, **ineffective**. Upper sides: ET Thm 1.1 + PNT; the §4 upper side also needs SCARCITY §2/z80. Consolidate the five Result lines into the AGENTS §0 format, e.g. one Result sentence plus a per-section table. Update "Review: none" to point to this file.
2. **§0 Triage.** "HEADLINE candidate (§§4–7)" should become **RECORD (§1D)**. It is a sharp almost-all theorem on the local statistics of ES solutions, not on their existence. Priority is unchecked; say so in the note.
3. **§6 Theorem, "This log exponent is sharp".** No least-missed quantity is defined for §6. Either state the sharp quantity (least missed `∏l^{max(1,e+2t)}` is `(log p)^{3+o(1)}` in probability) or delete the sentence.
4. **§6 notation.** Several symbols clash and should be renamed:
   * "fixed C / `≤U^C`" against `C=(pj+d)/m`;
   * `Y₁` against `Y=U^α`;
   * X (unit residue) against X (dyad in §4);
   * T (depth modulus) against T (Type in §1).
5. **§6.1, "(n,b₀)=1 by (10)".** This follows from the definition `m_*=4ADJY₁−1` and `(ga,P)=1`, not from (10). Minor.
6. **STATUS delta.** Add four things:
   * "in probability over primes";
   * the lower side has stretched-exponential interval exceptions, while the upper side holds only off `o(π(X))` (Markov on ET);
   * "locally liftable = residues of nonzero l-adic solutions";
   * "ineffective; no information at any given p, nor on ES existence".
   Keep it to at most 6 lines. Consider merging it into the existing z108 "Least denominator" row of §1D rather than adding a new row.

No fix is needed to any mathematical step of §§4–7.
