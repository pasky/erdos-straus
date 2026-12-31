# Hostile cross-lab review of z136 FOLD (`notes/z136/FOLD.md` @ `94ea0c03e`), reviewer Opus (B)

**Verdict: ACCEPT-WITH-FIXES.** §§1–4 (the main structural theorem) survive a line-by-line hand audit and an
exhaustive replay. §5 has **one real proof error**: the planted near rows (table rows 3–4) are not isolated when
`n≡−1 (mod 72)`. I give a counterexample below. The fix is a one-line restriction of the progression, and with it
the §5 theorem as stated holds. Nothing here is a proof of ES or a major flaw, and nothing needs escalating.
Triage BARRIER-SCOPED is right. STATUS delta: none.

Scope of the diff: `git diff fe0055107..94ea0c03e` touches only `notes/z136/FOLD.md`. There are no lane scripts or
data, so every replay below is mine, written from scratch in `mktemp -d` (`/tmp/fold_rev/34G1`), one process,
<1 GB, each run <45 s.

## 1. What the note actually proves (exact strength)

* **Main theorem (§§1–4).** At a prime `p≡1 (8)`, take any inverse class `{n,n⁻¹} mod p` holding two different
  pairs (1). Then the class contains its unique centered row `(q₁,q₂)` (both `A,B<p`), and that row is ordinary
  (`h=1`). So it is a Type II solution.
  * Strength: "square price at most two" is automatic, because (1) already imposes `d|4A²`, so `h|4`. The
    hypothesis is therefore just "two pairs satisfying (1) in one class".
  * The theorem says nothing about whether two pairs exist. The note says so itself (Scope, Gap).
* **Star structure.** The class is a star centered at the ordinary row, with at most one leaf per slot. It has
  three rows iff the center is ★ (`T=1`). The prices are `1,2,4` or `1,1,4` according to `v₂` of the even
  endpoint. Two-row classes have `T>1`.
* **§5.** On a positive lower relative proportion of primes `p≡1 (840)` with least nonresidue `>H`:
  * every multi-row class is a ★ star;
  * there are ≥J isolated near pairs of each price;
  * there are ≥J ★ stars of each pattern, those of pattern 124 having no ALLOY-§5 list output.

  This is qualitative (`≫_J (log Y)^{−4J}` minus `O(Y^{−2/3+o(1)})`) with no explicit constants. That matches §0's
  wording "positive lower proportion".

## 2. Hand audit, line by line (what I checked and how)

**§1, normalization (2).** Fully re-derived:
* `(d,A²)=(d,AB)=(d,B²)`, `D=AB/(d/h)`, `ph=4Guv−G(u+v)/C`, `G|phC`, `(G,h)=1` (by valuations at 2), `C=Gt`;
* `u+v=ec` with `h|(u+v)/t`;
* `ne=p+wu²` and `nv=pc+u`; pairwise coprimality of `u,v,c`;
* the Jacobi argument forcing `n≡7 (8)` at `h=2`, the sign being automatic at `h=1,4`;
* the parities, `e+w≡3 (4)` in all three cases, and the "one end `<p`" lemma (`A<p/e`).

All correct.

**§2, test (4).** I did not redo the descent (5) algebra symbol by symbol. I checked the sign steps (`j,k` both
negative ⇒ odd-`u` contradiction; `z≥0`), the converse via (6), and `u≡1 (4G)`. The test is also exhaustively
confirmed numerically (§3 below).

**§3.**
* Uniqueness of the near row per slot holds: `wu²|A²` with `v₂≤1`, against the forced `16|s`.
* "Any collision involves the centered ordinary row" holds, and so does the case split behind it.
* The derivation of (7), the ★ converse, the price pattern via `l=gcd(4,U)` and the repeat-2 cost formula
  `max(v₂(bu²),v₂(G²t²/b))=v₂(b)+2v₂(t/b)` all check, using `lb|t`. So does the parity flip of `t/(2b)` under (6).

**§4 (the core novelty; fully hand-checked).**
* (8) verified both by hand (skew-part argument) and numerically.
* (9) derived independently: the prefix-substitution argument giving `U_j=pref_r(H_i)` and `Z_iW_i=pref(H_i)`,
  and the r-letter trimming of both forms.
* Overlap ≤1, and the overlap-one exclusion: the L-run bound gives `e_i≤1+[e_j=1]`, which conflicts with
  `w_j≡2` against `z_i≡e_i−1 (4)`.
* The offset table A–D is complete. This includes the merged gap `w_j=v_i+1≢2 (4)` when `e_j=1`, and the zero gap
  across the boundary, which falls under A.
* Case A. It propagates to both indices (position `M−1` of `H_j` is the last R of `τZ_i`), giving `v₁=v₂`. I
  recomputed the `t=1` value `(1,v)Z_jτZ_i(0,1)ᵀ=v+e₁e₂v³` by hand: it is symmetric. With the common
  Cayley–Hamilton recurrence this gives `c₁=c₂`, then `c|vp` with `c>v`, so `p|c`, and so `q_i≡−1` is a square.
  Correct, and this is the only use of primality in §4.
* Case B against C/D is excluded by the offsets and k. B twice is excluded by the mod-e trajectory
  `(1,1)→(1,0)→(0,1)→(1,0)` and `e|a_i` against `a_i+v=e c_i` coprime.
* C twice gives identical words. For C against D, I checked the run lengths `e_i−e_j≡1`, `v_j+1≡1 (4)` and the
  terminal `LRR` against `RRR` clash.
* D twice: mod-2 reduction of Z to F, the prefix requirement `f≥e`, f even, `z−f=2+[f=e_j]` and z odd. All
  correct.
* The flow from §§3–4 to the main theorem (centered row present / absent) is complete.

**§5.** Hand-checked:
* the deletion count: positive depth gives `n≥(4Glb)³`, and `Y<n<4p` holds by the sign and §2;
* the `n>√P` count `O(P^{2/3}log²P)`;
* the BT/CRT relative cost `2^ω(n)/φ(n)` and its sum `O(Y^{−2/3+o(1)})`;
* planting probabilities `∏1/(n−1)`, the disjointness loss `O(1/log Y)` and the `p+5` squarefree bookkeeping
  (2: `v₂=1`; 3: avoid `4 mod 9`; 5, 7 automatic; `2/φ(q²)`);
* row 1: `b` squarefree odd (5 may divide b once, harmless: `α+2β=3`), `5V` squarefree, ALLOY §6 with
  `m=4·b·5·1−1=n`, `U=5≠1`;
* row 2: `U=4`, V odd, pattern 114;
* signs: `(−5/n)=(−4/n)=(−18/n)=(−9/n)=−1` for the stated n;
* the finite control at 5569.

## 3. Independent replays (exact coverage)

* **Exhaustive class census**, C engine `en.c` plus Python cross-check `check.py`. The census covers all pairs (1)
  at **all 2,490 primes `p≡1 (8)` ≤ 105,000**.
  * Completeness relies on §1's "one end `<p`" lemma, which I re-proved by hand. The engine enumerates `A<p`, the
    Legendre sign and all `d|4A²` with `n|1+4pd`.
  * Classes: 85,753 singletons, 41 two-row, 23,425 three-row, none larger.
  * **0 failures of the main theorem.** **0 non-star classes** (so no disconnected rows). Every three-row class
    has a ★ center (`d=gcd(A,B)`), and no two-row class does.
  * The three-row patterns split as `(1,2,4)`: 15,978 and `(1,1,4)`: 7,447.
  * Two-row patterns: one `12` and forty `14`; no `11` was seen, and the note does not claim one.
  * Python and C agree exactly on 17–30,000.
* **Test (4)** is exact at **both slots of every pair** at the 796 primes ≤ 30,000. 0 mismatches, comparing (4)
  against brute force over all `f|A²` (with `f<d` for ordinary input), including slots with label `>4p`. Of these,
  10,811 + 963 were repairable. Each repaired partner has both labels `<p`.
  * At ≤30,000 there are also 0 violations of "≤1 near row / ≤2 ordinary rows / no 2-ordinary+near" per slot.
  * The (2) identities were asserted at both ends of every pair.
* **(8)** `P_i=Z_iW_iC_iW_iᵀ` holds as a matrix identity on all 497 non-centered rows with `s>0` at `p≡1 (8)` ≤ 4,000.
* **§4 stress test without primality** (`absr2.py`). I built abstract rows from parameters
  `(w≤32, a≤60, c≤600, e≤80, v=4J)` with `e+w≡3 (4)`, `s>0`, `0<d₀<min q`, `q_j≡3 (4)`, `q_j<4p` and coprimality,
  for **any odd p** (no sign condition, no primality). That gives 3.87M row keys.
  * Exactly **one** opposite-end configuration occurs: `p=5973=3·11·181`, `q=(3299,7655)`, rows
    `(e,v,w,a,c)=(2,4,1,25,132)` and `(1,4,2,29,132)`.
  * This is precisely case A (`w_j=e_i`, `v₁=v₂`, `c₁=c₂=132`, `gcd(132,p)=33`). It is evidence that the
    combinatorics of §4 are tight and that primality enters only where the note says.
* **Repeated 2**: in every class with ≥2 ordinary rows (2,190 ordinary rows, p ≤ 20,000), `α+2β≥4` holds at `q=2`.
* **Examples.**
  * At 3361: ★ `(25,170,5)`, with leaves `(170,16830)` (h=2) and `(25,16975)` (h=4); the Type I triple
    `(17,2,173,25)` checks.
  * At 141481 the slot `A=180` has exactly the partners 15939 (h=1) and 157420 (h=2), with coordinates
    `(1,20,1771,9)`.
  * At 1038601 the slot `A=546` has exactly 80405 (h=1) and 1119006 (h=4), with coordinates `(1,42,6185,13)`.
    The repeat-freeness claim checks (`2·3·7·5·1237·13` is squarefree).
  * At 5569 there are 13 pairs, every class is a singleton, ★ is absent, and the triples `(63,89,4)` h=4 and
    `(84,3724,224)` h=2 are present. All nine residue lists of the finite control are reproduced exactly, and so
    is the depth cutoff `n<4p` (x=7 first depth and x=2 second depth exceed `4p`). `(2,1,701,18)` checks.

**Not checked:**
* the "static meaning" paragraph of §1 (the QUOTIENT overrun converse);
* the ALLOY S-cutoff and all-presentation remark in §3;
* the underlying SMALL §4 (11) and ALLOY §§2,5,6 results, which I take as given;
* priority;
* explicit analytic constants in §5;
* the §2 descent algebra symbol by symbol (it is covered by the exhaustive numerics instead).

## 4. Required fixes

1. **§5, planting table rows 3–4 (proof error).** The claim "(u,v)=1 by primality and `n≡−1 (3)`" is false. With
   `u=3`, `t=(n+1)/12` we get `v=het−3`, so `(u,v)=1` needs `3∤t`, which `n≡−1 (24)` does not give. When
   `n≡−1 (72)`:
   * `A=3t | B`, the true parameters are `G=9`, `t'=t/3`, and **`u'=1`** on the smaller side;
   * (4) passes (`t'=lb`), so the planted near pair is a **★ leaf**, not a singleton.

   Replayed counterexample, `n=71`:
   * `p=104281≡−18 (71)`: `(18,105750,72)` h=2 sits in the class
     `{(18,1469,1)h1, (1469,104299,5876)h4, (18,105750,72)h2}`;
   * `p=107201≡−9 (71)`: `(18,217422,144)` h=4 sits in a 124 star with ordinary `(18,3020,2)`.

   **Fix:** require `n≡23 or 47 (mod 72)` in rows 3–4, i.e. add `n≢−1 (9)`. That is still a fixed progression, so
   PNT/BT are unchanged. Then also state that `3∤het` (using `e≡−1 (3)`). With the fix, isolation is in fact
   automatic: `u=3≢1 (4G)` cannot occur in (6) at any depth. So "could only repair at positive depth" should read
   "cannot repair at all".
2. **§0/Actual exit (scope wording).** Say explicitly that "square price at most two" is implied by (1) (`h|4`).
   As written it reads like an extra hypothesis and overstates the specificity. Define "hard primes" in §0
   (least nonresidue `>H`) and say "relative to primes `≡1 (840)`".
3. **Statement form.** The main theorem is never displayed. Its proof is spread over §§1–4, and §4 opens with "Here
   is the remaining part of the proof". Add one displayed Theorem: "two distinct pairs in a class ⇒ the centered
   row is present and ordinary; the class is a star …", with a proof map (§1 one end `<p`; §3 collisions; §4
   opposite ends).
4. **Notation (§4).** Several symbols are overloaded against §§1–3:
   * `v` (the lift multiplier `4J` vs the coordinate `v` of (2)) and `t` (`r=tM−1` vs the `t` of (2));
   * `m` (label vs offset), `f` (divisor vs offset) and `k` (L−R count vs `k` of §2);
   * `C` (gcd vs word), `L` (letter vs the L of (5)) and `U` (word vs (5) vs ALLOY).

   Rename at least the lift multiplier and the offsets.
5. **Replayability (recommended).** The note's numerics (§3 examples, §5 finite control) are hand "substitutions"
   with no script. Add a small script under `scripts/` so they can be replayed, or cite this review's replay.

## 5. Falsifier and label check

* F1–F4 are honest and not overreaching. F3 is consistent with my composite-p stress test: the only
  opposite-end hit was composite and fell in case A.
* Label "PROVED elementary rel. SMALL/ALLOY (+PNT, BT, divisor bound for §5)" is appropriate for §§1–4. It is
  appropriate for §5 after fix 1.
* Triage BARRIER-SCOPED: agree. The theorem constrains only inverse-class moves, and §5 shows that collisions
  cannot be forced on a positive proportion. No STATUS delta.
