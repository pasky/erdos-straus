# Hostile cross-model review — z124 PATCH (Opus B)

Target: `notes/z124/PATCH.md` and `scripts/z124_patch.py` at `6cd2458b2` (diff `903e8d724..6cd2458b2`: only these two files).
Reviewer: Claude Opus (cross-lab to the Astra author). Review only; no edits to the work.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found. The theorem (1), the 7681 claims as literally stated and the
§5 two-box rule all survive hand audit and independent replay. The fixes are about scope and framing: the 7681 "lock" holds
for **one cell**, and its free dyadic mate is *not* locked (F1 below). **No CLAIMED ES proof; no major flaw.**

Triage: agree **BARRIER-SCOPED / METHOD-CX**, at most one FRONTIER §6 line. §5 is a reparametrisation of a Type II subfamily
(NULL-level as a method). STATUS delta: **none**, as proposed.

## 1. Coverage

**By hand (line by line):**
* §2: the shear algebra giving (2). With `T=[u,v]`, `R^{Δi}T=T[1,0;±2mΔi,1]` and `WS^{−Δj}W⁻¹T=T[1,±2mΔj;0,1]`, so the top-right
  entry is fixed and `a′=a±2mΔi z`, `c′=c±2mΔj z`. Also the one-shear impossibility, the lemma `gcd(x,y,2mz)|m` (cases t=0,
  `ℓ=p`, and `ℓ≠p` through `c=d²a±2dmb+m²e` with exact valuation t), and the ℓ-adic step from it to `2z|s−ηr₀`, which is
  valid even when `gcd(x,y)` has higher ℓ-powers than m. Then (3).
  *Parity remark:* for `R=S` the index m is even and z is **odd**, since u≡v mod 2. The proof never uses z even outside m=1,
  so this is harmless.
* §3:
  * Reflection invariance of both classes. The basis changes are `e₂−2ky e₁` and `e₁−2kx e₂`, and the determinant
    identity is `(z′−z)(2kDR−z′−z)=0`.
  * Termination, and the `z′<0 ⇒ η=+1` case.
  * `DkRz≤2N`. In fact it is `≤N` for η=+1, and for η=−1 it follows from convexity with `k²D≥2`.
  * The four data: `z(2kDR−z)=N−ηDR²`, `4k²N+R²≡0 (s)` and the norm equation `B²−D(k²D+η)R²=−N`, including that the
    radicand is not a square.
  * The min-of-five exponent 2/5, the σ₁(m) overlattice count, the Gram-I-mod-2 multiplicity ≤2, and the final exponent:
    `Σσ₁(m)(m²p)^{2/5}` gives `L^{14/5}p^{2/5}`.
  * Extra marks: the adjacent deletion to the identity for `L_M=1`. The EXIT count `a²≤p`, `a²V≤3p`, both divisor branches,
    giving `O(p^{1/3+ε})`. The mate formula, which is involutive and lands in the reduced strip since `|z|<U`.
* §1 corollary: `p^{2/5}L^{14/5}` at `L=p^{1/28−δ}` is `p^{1/2−14δ/5+ε}=o(h(−4p))` (rel. Siegel). The "simultaneously" clause
  is consistent with FREEFORM §12: that section counts exactly these h matrices and gives density one for `r_M≤p^ε` rel.
  Duke. The mate map is a bijection, so the proportions transfer. I checked this interface only; I did not re-audit FREEFORM.
* §5: both directions of the two-box rule, the bound `n≥utj` and hence `min(t,j)≤√H/u`, the coprimality
  `4u(n+j)=p+q` with `q<p`, and the union over `u|g` giving `Div(gm)`, `Div(gW)`. The three example tuples check, as do the
  hits `74|1924`, `74≡−481 (15)`, `t=555/15=37` and `29|841` at q=3. The pigeonhole remark is correct, because all residues
  involved are units mod `4m−1`.

**Independent replay.** I wrote fresh code with my own matrix conventions in `/tmp`, without importing the lane scripts. The
memory limit was ≤950 MB and each script ran in under 90 s.
1. All displayed matrices in §4 reproduce exactly: (155,52,67), the swap (67,52,155), the 193 cuts, the formal cut
   `[−7,10;50,−99]` and the swap cut `[−7,2;62,−1115]`, and `D₀F` symmetric. All three payments give `(p,0,0,1)`. The 193
   cut has vertex images −10/99, −3/49, −17/149 and −7/50, all in (−1,0). The 7681 swap cut sends ±1 to 5/1053 and −9/1177,
   which straddle 0.
2. **Minimum at 7681, independent of the engine.** II₁ fails at 193, 3361 and 7681. I used a complete parametrisation of
   symmetric `A^uB^vA^w`: `4uw=p+e`, `e v=u+w`. I sanity-checked it on 82 found words below 400, each verified as `D₀F`
   symmetric. Hence `r_sym≥3`, and with the exhibited words `r_sym=L_M=3`. The HALF §5 reduced winding-one rule at
   (155,52,67) also fails by hand: `68∤104`, and no divisor of `1959=3·653` is `≡26 (155)`.
3. **Row misses and the (4) descent.** I compared a canonical enumeration under (3)–(4) (`z≤√(2N)`) with a **direct brute
   force of (2)** over signed divisor pairs with `z≤3000`. This was done at m=1,2,3 (odd z for even m) for p=193, 409, 1129,
   2689, 3361, 4729 and 7681. Brute ⊆ canonical in every case, so the descent is empirically sound. The 7681 orbit
   {(67,52,155),(59,44,163)} is absent from both. At 3361, (55,48,103) is absent and (31,24,127) is present, as claimed.
   EXIT §5 at 7681 by hand: `a=15` on both mates, `p+a²=7906=2·59·67`, and no `b≡2 (4)` has `225|b+1`.
4. **Locks on F=(488,2,2,1,3,4,4).**
   * All 21 position pairs: I re-derived the bilinear model, checked it at random points (`ABC≠0`), and found no
     nontrivial integer solution.
   * 505×505 formal prefix pairs: no SEAM contact `|a+d|=|b−c|`. Exactly 505 folds pass ORBIT (2), all with `b=c` and
     reconstructing F.
   * The turns of `rev F` are the reverse of those of F, and no turn passes `private_i` (lane function).
5. **§5 versus brute force.** I compared the rule with a direct enumeration of winding-one O-returns `X=A^uB^tA^w`. Y is
   decoded from `D X D⁻¹`, with t≤4p and w forced below p. This was done for every label `u|H` at every prime `p≡1 (8)`
   below 2400, plus 3361 and 7681: 876 labels with **0 mismatches**, per label and for the joint (5) over labels. Every
   solution also satisfies (6) and `min(t,j)u≤√H`.

**Replay only (single engine, not independently re-derived):**
* Uniqueness of the shortest half-pair at (155,52,67). VERIFY §4's `graph/costs/top/allpairs` returns exactly
  `{((488,2,1),(4,4,3,1,1))}`. I found no cheap independent enumeration of 7-run symmetric words.
* The `private_i` and `ii_control` routines.
* The author script `z124_patch.py` itself: `PATCH: OK` in 3 s.

**Not checked:**
* Upstream geometry (HALF §1 midpoint identification, EISEN realization, ORBIT §3 two-halves bound).
* FREEFORM/Duke inputs.
* The F2 "multiplier" values at 193 and 7681.
* The open/non-overlap geometry beyond the vertex-image checks above.
* Any priority search.

## 2. Findings and required fixes

**F1 (required; §0 Result sentence 2, §4 heading and 7681 bullet): the lock is cell-specific, and the free mate is not
locked.**

The engine (replay) gives the shortest approaches at the related cells. The center (155,52,67) has 1, the swap has 2, and
the dyadic mate has 10 in each of the orientations (−59,44,44,−163) and (−163,44,44,−59). All cost 3. On these mate words,
several of the §4 tests **succeed**:
* **ORBIT literal fold that pays II.** The approach `(17,39,2,5),(113,183,1)` to `[−59,44;44,−163]` has the formal cut
  `(17),(113,6)` with matrix `[−3,−226;−2,−2711]`, so `λ=1/113` and `B=113=g_B`. The fold (3) gives
  `(17,678,1),(113,6,1921)`. I verified independently that its matrix is `(7681,0,0,1)`: winding one, Type II.
* **Two-run signed changes of index 3.** For example, on `(47,26,1,1,2,2,41)` at positions 1 and 4 (`W=AB`, `m=3`).
* **Private-I turns.** (47,286) on that word; (11,1222) in the other orientation.

None of this contradicts a stated claim. §4 checks only index-1 rows and EXIT at the mate, and §1 says the free mate
operation "is only for the obstruction". But the §0 wording ("a global symmetric minimum resists … SEAM and redistributed
ORBIT"), together with §1's "even allowing any approaches to any of their mates for free", invites the reading that the
7681 orbit is locked. Required changes:
* (a) Say in §0 and §4 that the arbitrary-index, SEAM, ORBIT and private-I locks are on the unique shortest word of the one
  cell (155,52,67).
* (b) Add the mate calibration above: one cheap fold away, via a different center, II is paid. This is the
  strongest single data point for the note's own "choose another center" scope sentence.

**F2 (required, small; §0 Result vs §1/§3): naming.** The same operation is called "free Hadamard mates" in §0 and "dyadic
mates (SEAM §2)" in §§1, 3. Use one name.

**F3 (recommended; §4 swap sentence).** "The swapped center (67,52,155) has a different shortest approach" should read "has
two shortest approaches, e.g. …". The engine also lists `(484,3,1,1),(4,8,2,1)`.

**F4 (recommended; §5 after (6)).** Record the equivalent classical form: multiplying (6) by 4u gives
`p≡−4uh (mod 4ut−1)` with `h|ut` and `u|(p−1)/4`. Readers will then see at once that the two-box rule is a reorganised
Type II subfamily (first run dividing H), consistent with the note's own "not a new covering theorem".

**F5 (optional; §5 "Pointwise gap").** The saturation input needs
`τ(m)+τ(W)+τ(g)>φ(4m−1)` (up to residue collisions), so it is only conceivable at `m=p^{o(1)}`. Say so, so that the input
is not read as a plausible route at general m.

**F6 (optional; §3 Extra marks).** The displayed EXIT test omits EXIT (9)'s `V≡3 (4)`. This is harmless for an upper bound,
but say that it was dropped. The script keeps it, and at 7681 the miss holds either way.

## 3. Debate points (no change required)

* **Value of (1).** The theorem excludes only changes of index `≤p^{1/28−δ}` on 1−o(1) of the centers. Shortest words carry
  intervening continuants of arbitrary size, and F1 shows that index 3 already moves at a neighbouring cell at p=7681. The
  scope sentence covers this. The result is a sparsity statement about which centers can host small-index changes. It is
  not an obstruction to descent.
* **Labels.** "PROVED rel. …" is appropriate for §§1–3 and §5. §4 is "exact single-engine EVIDENCE", which is conservative.
  With this review, §4's row/EXIT misses, signed changes, folds and SEAM have an independent second implementation. The
  uniqueness claim does not. After the fixes it could be relabelled CERTIFIED for those items, with uniqueness remaining
  single-engine.
* **Screens.** F1, F3 and F4 are correct as written. F1: no negative cell at odd squares, since −1 is a non-residue mod a
  `3 (4)` diagonal. F3: §5 uses `q<p` prime-level coprimality. F2 I did not check.

## S1 — recheck of author pin `cd56b58f1` (supersedes `6cd2458b2`)

Scope: `git diff 6cd2458b2..cd56b58f1`, which changes only `notes/z124/PATCH.md` and `scripts/z124_patch.py`. I checked
the updated wording, the mate calibration and the script changes, and nothing else.

**Final verdict on `cd56b58f1`: ACCEPT.** All of F1–F6 are addressed correctly.

* **F1 (lock is cell-specific).**
  * The §0 Result now limits the arbitrary-index, SEAM, ORBIT and private-I locks to "the unique shortest half at
    (155,52,67)", and says that both the swap and the dyadic mate pay II by literal folds.
  * The new "7681 calibration" paragraph in §4 says that only the index-one row and EXIT misses cover the whole mate pair.
  * The fold description is right. At `λ=1/113` the f completion turns `A^113 B^6` into `A^1 B^678`, giving
    `(17,678,1),(113,6,1921)`.
  * "Different choices of minimum, not a path operation" is the correct caveat.
* **F2.** The note now says "dyadic mates (SEAM §2)" throughout.
* **F3.** The swap has two approaches, listed exactly.
* **F4.** The congruence `p≡−4uh (mod 4ut−1)` has been added after (6).
* **F5.** The `m=p^{o(1)}` saturation remark has been added.
* **F6.** The note now says that `V≡3 (4)` is dropped.
* **Other edits, all correct.**
  * The quantifier in §1 changed from "any" to "some" return, which is the intended meaning.
  * The `p≡1 (4)`/`(8)` split between the graph, mate closure and density is accurate.
  * The odd-z remark for `R=S` was added to §2.
  * The t=0 divisibility step now states `ℓ|z`, which was implicit before.
  * §4 gives `r=1` at all three primes, with the 3361 pair `(1,290,29),(841,10,29)` taken from the §5 example.
  * New Scope sentence `m≥2w`: true. The minus-continuant with digits ≥2 does not decrease under extension at either end.
    A random check of 2000 words found 0 violations.
  * The Review line describes this review's coverage accurately.

**Replay.** I copied the scripts at `cd56b58f1` to a temporary directory and ran them; the output is `PATCH: OK` in 3.4 s.
The engine reports 1, 2, 10 and 10 shortest halves at the four cells, matching my earlier run. With my own independent
matrix code I reproduced:
* the 3361 II pair, giving `(p,0,0,1)`;
* `(484,3,1,1),(4,8,2,1)` at `[−67,52;52,−155]`;
* `(17,39,2,5),(113,183,1)` at `[−59,44;44,−163]`.

**Residual nits (no change required):**
* The Label line drops the word "single-engine". The Review line carries that caveat instead, which is acceptable.
* I did not check the new F2 wording ("product of the coprime parts of the middle lengths", 74 and 5), as before.

Triage: BARRIER-SCOPED / METHOD-CX. STATUS delta: none.
