# Hostile cross-lab review of z133 LOOP (Opus, of Astra work)

Target: `notes/z133/LOOP.md` at `e7124b2b0`. That commit adds only this note: no scripts, no data and no master-file edits,
so the lane rule is respected. Reviewer: Claude Opus (other lab). Scratch work: `mktemp -d` → `/tmp/tmp.ER4G3rP39s`
(`chk.py`, `desc.py`, `desc2.py`, `inv.py`, `s6.py`, `c2521.py`, `emp.py`, `ex.py`). Each script ran as one process under
`ulimit -v 1000000` and `timeout 45`, and each finished in under 5 s.

**Verdict: ACCEPT-WITH-FIXES (minor; form and scope only).** I checked every main deduction line by line and found no
mathematical error. Triage **BARRIER-SCOPED** is correct: it gets one FRONTIER §6 line, with `STATUS delta: none`. There is
no claim of ES, and none is implied.

## 1. What was checked by hand (line by line)

* **§1 chart (1)–(2).** I verified each identity by expansion: `EF=A²+nd`, `n|p+4E` (`=nk`), `nm=1+4pF`, `x=(pA+E)/n`,
  `B=(A+pF)/n` and `EB=xA+pd`. The converse holds via `16EF≡16A²≡1 (n)`.
  * At `d=0` every ordinary Type II triple is included, and `p/4<x<p/2` holds.
  * The mark is necessary. If ℓ|A then `(ℓ/n)=1`: for odd ℓ this is reciprocity with `n≡−1 (ℓ)`, and for ℓ=2, `A` even
    gives `n≡7 (8)`. Hence `(E/n)=1` and `(p/n)=(−E/n)=−1`.
  * The mark is symmetric, because `nm≡1 (p)`.
  * `A=B` gives `n≡±1 (p)`, which is unmarked.
  * The turn/axis lemma holds: if both coordinates rise then `d'−d=aF+bE+abn>n`, which contradicts `2H<n`. With no turns,
    the three-packet argument puts every packet on one axis.
* **§2 descent (3)–(5).** These hold.
  * `D=4r−σ` and `r=A−4Q` follow from `16A²−1=n(4A−σ)`. The identity `ef=DQ+r²` holds.
  * `e'=f−Du` and `f'=e−Dv`, so `Q'=Q+δ+γ−DL`, and `Q'−δ=ve'`, `Q'−γ=uf'` (u and v swap).
  * The step is injective by the explicit inverse.
  * The size bounds hold: `Q>0` when `A>H`; `e,f>2.85r`; `0<e',f'<0.45r`; `A>4.8r`.
* **§3 unit-error theorem.** PROVED.
  * The no-turn infinite descent is valid. `Q≥2` comes from `vf=Q−1`. The case `r=0` gives `e=f=1`, hence `Q=1`, a
    contradiction. For `r≥1`: `e>D` and `r²≠D`, so `r²>D` and the step applies. The new `Q'≥2`, and A strictly decreases.
  * The shared entry divides `2n` and is coprime to n, so it is 1 or 2.
  * The case 2 forces A odd and `n≡3 (8)`, so `(−2/n)=+1`, which contradicts the mark.
  * The converse needs `A≥4`, and `B≥4` at `d=−1`.
  * The "supply" family (`p≡1 (24)`, `E=2`) is right. It is unmarked by the same `(−2/n)` argument.
* **§4 Proposition (6).** I re-derived every step.
  * **Terminal `r≥1`:**
    * `r²−δD≠0` because `(r,D)=1` and `D≥3`.
    * `|ee*|≤25rH`.
    * Each partner lies in one residue class mod `D≍r`, which costs `O(H/|a|)`.
    * Mixed case: `a≡b (D)` and `a≠b` (equality would force `Q=−γ` or `Q=−δ`), so `max≥D/2`.
    * Same-type case: `16ab=1+jD` with `0<|j|≪H` (the companion product check is `e*f*≡r⁴/(ef)≡1/16`). The dyadic
      divisor-sum argument is correct: there are at most 4 residues of r mod d, the `R/d≫1` and `J/d≫1` ranges are
      respected, and the total is `Σ1/|ab|≪log³(2H)`.
  * **Terminal `r=0`:**
    * `A=4ef`, so `e,f|A`. If this terminal were the original, `(e,A²/e)` and `(A²/f,f)` would be two distinct ordinary
      packets at the slot, and the slot would be deleted. That fact depends only on `p mod n`, so the phrase "before p is
      given" is legitimate.
    * With one error zero there are at least 2 inverse steps (σ parity). `Q₁=16tL`, and `Q₂≥4A₁L` gives `A≥1024tL²`,
      hence `t≪H+T^{1/3}`.
  * The size claim `n<p/2` follows from `k≥3` (`k≡3 mod 4`) and `A+4H<n`.
* **§5 density.**
  * BT, fixed-AP PNT and `n/φ(n)≪loglog` are used correctly.
  * The exponent `2+ε` is exactly what makes `N/T≪(log T)^{−1−2ε}` summable with the loglog loss.
  * The range `√X<T≤X` contributes `≪(log X)^{−2ε}(loglog X)²`.
  * Conditioning on `(q/p)=+1` for `q≤Y`:
    * It kills every marked `n≤Y`.
    * Conditioned on it, the cost of one residue at n is at most `φ(840)·2^{ω(n)}/φ(n)`. The factor 2 comes from each
      `q|n` with q outside 840, and the factor `φ(ℓ)` from each `ℓ|840`. I checked this by prime powers.
    * Constants are uniform in Y once X is large.
  * The graph proof is right:
    * A bundle confines both ends.
    * In a star, the common x and `E≤2b(n)` give `B>p`, and then `E_B=(km−p)/4>m/2>2b(m)` kills a second same-x edge at
      the leaf.
    * A bundle at a leaf contradicts the common x.
* **§6 barren components.**
  * The empty-slot check is right: E=4 is impossible because A is odd. A small F forces `D≤16`, `D≡1 (4)` and `f|r²`,
    using `(f,n)=1`.
  * In the star leaves `F|d` with `|d|<F`.
  * The bundle `m=(16p+1)/n≡3 (8)` is right.
  * Chebyshev over a disjoint finite set of labels (variance ≤ mean), followed by fixed-AP PNT, is fine.
  * The order of quantifiers is fine: Y, then c(Y), then the labels, then p large.

## 2. Independent replays (EVIDENCE)

| check | result |
|---|---|
| 2521 rows `(688,3,917;4)` d=+1, `(632,95,1743;262)` d=−1, `(644,12,483;9)` d=0 | all exact: E=5, 33, 16; marks −1 at both ends; `2521≡1 (840)`; 2525=25·101, 10085=5·2017 are prime-correct |
| packet enumerator vs brute divisor search (p∈{13,29,73,409,1009}, A<200, \|d\|≤12) | 623 packets, 0 mismatches |
| §3: every prime `p≡1 (4)`, `p<1600` (119 primes), `A<700`, d=±1 | 243 marked slots carrying both signs, all with `n\|p+4` or `n\|4p+1`; 0 ±1 turns; 110 unmarked slots with both signs (consistent) |
| 2521, marked slots `A<20000` | 18 with +1, 2 with −1, 0 with both (as claimed) |
| supply family `p≡1 (24)`, `73≤p<5000` | 76/76 have E=2 at both signs, unmarked |
| actual turns, H=12 (p<1200, 48≤A<600) and H=2 (p<700, 8≤A<3000) | 743 turns; identities (3) all hold; no turn at an undeleted slot with `n≥p/2`; all 645 `r=0` originals sit at doubly-paid slots (the deletion step is essential, as the note says); one-axis lemma 0 failures |
| abstract inverse chains (1349 random valid states, 4 inverse steps) | (5) and injectivity hold (down∘up = id); whenever `r>20H`: `A'<A/4` and `0<e',f'<r/2`, 0 failures |
| §6 empty slot: all primes `n≡3 (8)`, 11≤n<4000, 3 primes p per class `n\|p+16` / `n\|16p+1` | 840 tests, 0 payments (also none at n≤575, so 575 is a convenience, not sharp) |
| §6 explicit star (n=587, p=335161≡1 (840)) and bundle (p=2578801, m=70291≡3 (8)) | E=4 / F=4 packets present for all six `d≡1 (4)`, `\|d\|≤12`; no ordinary packet at the centres, leaves or bundle ends |

**A control the note lacks (EVIDENCE).** I took the first 8 primes `p≡1 (840)` from 100801 onward, with budget `n^0.4`
(ε=0.1). **Every one** has 2–7 marked, undeleted slots carrying a turn. Many of them sit at `n≈p/3` (k=3).

Example: `p=110881`, `n=37235`, `A=9309`. The turn is `(E,F,d)=(206,410726,−55)` with `(74676,1141,−39)`, and the budget
holds at both ends. A second turn at the same p is at `n=4127`: `(4264,273,24)` with `(137,8527,25)`.

This fits the proof: the `T≍X` term decays only like `T^{−2ε}log³`. It does mean that the positive-density, turn-free set
is purely asymptotic and that, at computable sizes, turns are ubiquitous. "No numerical onset" understates this.

**Not checked:**
* the asymptotic density statements numerically (they cannot be checked at any feasible size);
* the graph structure of §5 at any actual p in the good set (no such p could be exhibited);
* Lean;
* priority beyond the note's own pointers (`WINDSEMI` §§12–13 give the d=0 analogue, (16), and that analogue is cited).

## 3. Debate and challenges

1. **Is this a barrier, or a tautology?** The barren components in §6 are the trivial axes `E=4` (at `n|p+16`) and `F=4`
   (at `n|16p+1`). They pay never because `4∤A²` when A is odd. "Rich" means many edges, not structural richness. The real
   content is §§4–5: a turn count that is uniform in p, below `√n`. The consequence is that any local "two-error
   collision ⇒ payment" scheme at budget `n^{1/2−ε}` sees only stars and bundles on a positive-density set of p. That is a
   scoped no-go, so the classification is BARRIER-SCOPED, not BROAD. It says nothing about budgets `≥√n`, nothing about
   the complementary density, and, by the control above, nothing visible at computable p.
2. **The deletion is not cosmetic.** All 645 `r=0` originals in the replay lie at slots with two ordinary solutions.
   Without the deletion, the one-zero-error `r=0` family would cost roughly T classes, and (6) would fail. The note says
   this, and it is correct.
3. **"Before p is given."** This is valid only because both the deletion and the turn depend on `p mod n` alone. It is
   true, but worth one explicit sentence.
4. **§3 is the cleanest new item.** It is an elementary PROVED statement for every prime `p≡1 (4)`, and its
   `n|p+4` / `n|4p+1` conclusion is classical. It does not supply payment where the classical tests fail (2521).

## 4. Required fixes (by location)

1. **Prior-comparison paragraph.** The citation "z133 CRUX §§1–3 (`52017bc0f`)" points to a commit that is **not** an
   ancestor of `e7124b2b0`, and `notes/z133/CRUX.md` does not exist in that tree. Make it resolvable: add a relative link
   after the merge, or state that it lives on another branch.
2. **§0 Result.** Make the scope precise:
   * the budget is `|d|≤min(b(n),b(m))` at **both** endpoints (§5);
   * replace "There can be arbitrarily many…" with "for each M, on a subset of positive lower relative density…".
3. **§0 Label.** §4 is elementary (divisor sums only). The dependence on PNT, BT and `n/φ(n)` belongs to §§5–6, so write
   "§§5–6 also relative to…".
4. **§5 part 2.** Define "such turn" explicitly: a turn at a nondeleted marked slot, with both errors at most `b(n)` at
   that slot only. This is the stronger statement that the graph proof uses.
5. **§6, star bullet.** The words "For fixed n,d and p large, `F>2n`" are wrong as worded, because F does not depend on p.
   `F>2n` holds for n large, given `|d|≤n^{1/2−ε}`. Also state `F<B<m`, which the "inverse congruence at m" identification
   uses.
6. **§0 or §5, onset.** Add the control from §2 above, labelled EVIDENCE: at `p≈10^5` with ε=0.1, all 8 sampled
   `p≡1 (840)` have 2–7 marked undeleted turns, mostly at `n≈p/3`. This prevents anyone reading the positive density as an
   observable phenomenon.

Optional: add the one sentence from §3.3 above to §4; and note that the 575 cutoff in §6 is not sharp.

## 5. Triage and master-file proposal

* **Triage:** BARRIER-SCOPED.
* **FRONTIER §6:** one line, for example: "Two-error turns at one Type II p-slot: at budget `n^{1/2−ε}`, for a positive
  lower-density set of `p≡1 (840)`, the marked relaxed graph after deletion is stars and bundles. Barren E=4/F=4 axes
  exist with both error signs. Unit-error overlap reduces to `n|p+4`, `4p+1` (z133 LOOP; PROVED rel. BT and fixed-AP PNT;
  asymptotic only)."
* **STATUS:** none. **Labels:** PROVED stands for §§1–4 and §6's elementary parts. §§5–6 density is PROVED relative to
  the stated inputs.
