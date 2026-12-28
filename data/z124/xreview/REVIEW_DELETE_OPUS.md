# Cross-model hostile review: z124 DELETE (`notes/z124/DELETE.md` @ `b246aa709`)

Reviewer: Claude Opus (side agent z124-rdelete). Author lab: Astra. Diff `903e8d724..b246aa709` touches only the
note (164 lines); there are no new scripts or data. The §6 engine is an inline heredoc.

## Verdict

**ACCEPT-WITH-FIXES.** The rigidity theorem in §§1–3 holds as stated. That is: at a prime missing `II₁`, take a
shortest approach (`n=L(M)`) to a nonportal midpoint with `n∈{2,3}`. Then every pair of independent whole-triple
replacements reaching winding `n−1` is symmetric. Applied twice, this blocks Type II along the 3→2→1 chain. I found no
mathematical gap. The required fixes are expository: an unjustified tape exchange, sign-of-z bookkeeping, one
mis-scoped phrase in §0 and one loose citation. None changes a claim.

No CLAIMED proof of ES, and no result that bears on ES directly. Triage **BARRIER-SCOPED** agreed, giving one FRONTIER §6
line. STATUS delta: none, agreed.

## What I checked, line by line

**§1 Lemma 1.**
* The quotient is `old·new⁻¹ ~ C^m H^j` with `m=i+k−l`. The f and g images of an element of Θ are conjugate by D,
  and the 1-mod-4 lifts are preserved, so the traces `2−4mj` agree exactly. Hence `m_f j_f = m_g j_g`, and `m` has the
  same sign on both tapes.
* If `m=0`, the homogenized `Φ+2e` of a pure power is 0. If `m<0`, inverting gives `R^{2j}L^{2|m|}`; its homogenized
  `Φ` is `2j−2|m|`, which `2e=2(|m|−j)` cancels. Either way ν(quotient)=0. That contradicts ν=1, which is additive.
  ✓ So each tape is a contiguous deletion.
* Simultaneity. `c=|P′|−suffix` and `c+d` meet at the same downstairs cell by the LOAN §2 suffix median. Also
  `c ≤` the common prefix, because the deletion is contiguous. So the tile pair at `c` is the same upstairs on `P` and
  `P′`, and it is feasible on `P`. Ordered comparable cuts are realizable together. ✓ The construction is
  robust: it works with whichever split the longest common suffix picks, because the switch loss depends only on
  `(P,P′)`.
* Comparability with the midpoint via THREE (15) gives `i<a ⇒ j≤b`, so the cuts are totally comparable with the
  midpoint. A loop that is entirely before (or entirely after, by star) gives `J′` with `ν(J′J′*)=n−2`.
  This minimality is **local, at M** (`L(M)`), not a global or odd minimum. That is consistent with every later use
  (see "shortest vs odd" below).
* (1), (2): `M F = o(G) M` follows from `M=o(Y)⁻¹DX`. `U,K<p` holds (with `U≤K`: `K≤p/U+U−2+1/U<p`). The comparability of
  `W_f` with `rev V_g`, and of `W_g` with `rev V_f`, holds because both are prefixes of `rev Y` (respectively `rev X`). ✓

**§2 Opening.**
* At least one of the two compared pairs is nonempty on both sides. I checked all four ways both could fail; each
  empties V, W, F or G. ✓
* The color exchange `S`: `SAS⁻¹=B`, `M↦S⁻¹MS⁻¹=−[K,−z;−z,U]`, `D↦−diag(1,p)`. ✓
* (3) is the skew part of `MF`, and `EFᵀE=rev F`. ✓
* Two-run case: `F=A^aB^b`, `G=B^hA^e`, and the (1,1) entry gives `λz=0`. ✓

**§2.1** (sympy, `sym.py` below).
* `ab=e(h+k)`, `λz=2eh`, `a−e=λU`, `λK=b−h−k+4ehk`, and `λp=aK+bU−2abz` all hold identically on the solution, and
  the full matrix equation is satisfied.
* (4): `k=b−h+2bhU/z` and `K=2zk−bU/e=4Ubh+2z(b−h)−bU/e`. ✓
* `z>0`, `k>b`, `z/2|bh`. ✓
* The negative-center `z=2` exclusion gives `p=UK−4=4s−(1+s)/t` with `t=(K+1)/4`, `s=Ut−1`. That is `II₁` (D₀=1,
  a=s, b=1, d=t). ✓
* (5), all four branches of the coefficient bound, including the `h=b=1` positive case. That case needs `e≡3 (4)`,
  `e|U`, `U≥9`. ✓
* Exit geometry. `M` maps f-chart to original g-chart: the cell is `{x∈Q: Mx∈Q}`, from `y=(EYE)⁻¹DXx`. For
  `N=A^{−r}M` with `r≤b` and (5):
  * `N(0)=z/(K−2rz)` and `N(1)` lie in `(0,1)`;
  * `N(∞)=U/(z−2rU)` and `N(−1)` lie in `(−1,0)`;
  * `N⁻¹(∞)=(K−2rz)/(2rU−z)` and `N⁻¹(1)` are both `>1`, and the original side `[1,∞]` is the normalized-A
    g exit (`o(B⁻¹)=A`).

  So the only exit is g-B. The forced return to `M` closes the same winding-one loop `WV` inside `J*`, which contradicts
  `L(M)`. No intermediate matrix is diagonal. ✓
* Case `W_g=∅`. The cell is `MB^r=(A^{−r}M)ᵀ`, and a forced entry follows by the Fricke/star symmetry. (5) depends
  only on `(F,G,M)`, so it transfers. ✓
* Star preserves the pair `(W_f,rev V_g)`. I checked this: `W′=V*`, `V′=W*`. ✓
* Falsifier sweep (`bf21.py`): all `F=B^bA^a`, `G=B^hA^eB^k` with `a,b,e,h≤40`, `k=ab/e−h`. Solving `MF=o(G)M` for
  symmetric `M` (any sign) gave **956** reduced prime-determinant solutions. Exactly one violates `z>0 ∧ k>b ∧ (5)`:
  `p=29`, `(U,z,K)=(3,2,11)`, negative, `F=(1,12)`, `G=(1,3,3)`. This is precisely the excluded `z=2`
  negative-center case, and 29 has `II₁` (`t=3,s=8`). The note's case split is sharp.

**§2.2.**
* `j−h=λK`, `jk−eh=λz/2`, `ij−hl=−λz/2` (sympy). `λ≠0 ⇒ k≠e, i≠l` by `|z|<K`. ✓
* The midpoint lies inside an A-run of T. The fully-empty other pair forces `i=l`. ✓
* Opposite-sides argument, including split blocks: each split or same-side configuration forces `k=e` or `i=l`.
  Checked case by case. ✓
* `u≤l`, `v≤k`. The complete-run argument: if `V_f` starts with B and `X_f` ends with B, then
  `B^{x+j}A^{k+l}B^h → B^xA^{l−u}B^h` loses no switch. Strictness `u<l` is needed and supplied by `i≠l`. ✓
* (6) and the B-run counts. `n−2` with `D₀=D`. `n−1` with `diag(1,p)`, which has `n+1` exchanged-B runs, the midpoint in
  an exchanged-A run, and two complete runs removed. ✓
* The four subcases. The matrices are recomputed in sympy and the conclusions checked by hand:
  * `σK=1`;
  * `K=4xy−1`, `z=2wK−2x ⇒ w=0`, `4sx=p+U`, a genuine positive one-turn approach (indeed `II₁`);
  * `p|K`;
  * `x,y≥0`, not both 0, a cost-one approach.

  The cases are exhaustive for `n∈{2,3}`. ✓
* The final periodicity argument: both windows have length |F|, contain the midpoint and lie in one |F|-periodic
  stretch, so deleting either window gives the same word. The g output is therefore the reverse of the f output. ✓

**§3.**
* A symmetric whole-triple replacement is exactly a HALF §5 deletion, because HALF §5's test is necessary as well as
  sufficient. So HALF §5 "Geometric deletion" gives `L(M′)=2`.
* `M′≠O` because `L(O)=0`.
* Portal `diag(1,p)`. Conjugating the symmetric contact loop by S gives a based symmetric winding-one positive pair.
  HALF §1 forces outer A's, and a symmetric pair with equal middle powers is `II₁`. The lift sign is forced by the 1-mod-4
  diagonals. ✓
* The second step then falls under the Theorem at `n=2`. ✓

**§5.**
* Test 1 (necessity and sufficiency). The steps:
  * `qL=pj+s` and `j|st` come from EISEN (7).
  * `q≡−1 (mod j)` gives `j|tL`.
  * `δ≡st/j (mod q)` with `st<q` gives equality.
  * Conversely, `(q,t)=1` gives `q|pj+s`.

  Edge case: `q=p` gives `δ` not in `[1,q)`. The test then correctly fails.
* Test 3: `h|u,s`, `d(4usm−ph)=u+s` and the uniqueness of m. ✓
* 3361 example by hand: `q=1159`, `δ=1` because `1159·29=33611`, `L=841`, and the partner is `(1,290,29)`. ✓

**§6.**
* Replayed the inline heredoc verbatim: 0.15 s, 7 rows. The output matches the note, including `3361:(2,11,5,9,101)`
  and an empty list at 7681.
* Third, independent enumeration (`c1.py`). It enumerates `(x,y)`, sets `n=4xy−p`, lets odd `r` run over `r²|n` and
  sets `D=n/r²`. It uses neither the note's loop order nor MINWIND's quadratic. It gives the same lists at
  13, 37, 97, 181, 193, 3361 and 7681. Sanity check: at 29 (which has `II₁`) it finds packets including `r=1`.
* `7681≡121 (840)`. The Type II identity `4·17·113−114/38=7681` holds.

**End-to-end instance replay** (`tri.py`, 0.4 s). Take HALF §6's 3361 word
`T=(29,291,2,2,189,10,29)`, which HALF §6 states is shortest at negative `(55,18,67)`. I enumerated **every**
independent whole-triple replacement pair on `T` and `rev T`, with the new exponent `l` up to `i+k+3000`, so beyond
Lemma 1's `l<i+k`. I tested each with `DF′=o(G′)D`. There is exactly **one** hit, `(29,291,169,10,29)` with its
reverse. It is symmetric and has `l<i+k` on both tapes, as the Theorem and Lemma 1 predict. On that cost-two output
there are **zero** hits, as §3 predicts. This is a single instance, so it is a consistency check only.

## Shortest vs odd, and symmetry transport
* Every use of minimality is through `L(M)` at the specified midpoint: the loop is not before or after the midpoint,
  the forced revisit of `M` in §2.1, and the shorter approaches in §2.2. The note never needs a global odd minimum, and
  it says so explicitly (§1). ✓
* Oddness enters only through the sign σ, the `z=2` negative-center exclusion (`II₁`), and the `D₀` B-run count. ✓
* Transport to the new midpoint is not by fiat. §3 supplies `L(M′)=2` (HALF §5), symmetry (final §2 paragraph) and
  nonportality. Those are exactly the Theorem's hypotheses at `n=2`. ✓

## Required fixes
1. **§2, opening sentence ("By exchanging tapes if necessary"), and §2.2 ("reversing both tapes … Reversal exchanges
   the pieces and signs of z").**
   * Pure tape exchange is **not** a global symmetry. Star reverses and exchanges, and star preserves the pair
     `(W_f,rev V_g)`, so star cannot be what is meant. Justify the exchange locally. In normalized charts the two
     tapes have identical exit rules (`[0,1]`→A and `[∞,−1]`→B on both), and the exchange is the algebraic substitution
     `M↦pEM⁻¹E∝[U,−z;−z,K]`. So the local lemmas (the §2.1 exit test) transfer, and the global steps (revisiting M,
     shorter approaches) are tape-symmetric.
   * Star itself leaves z unchanged (`Mᵀ=M`). Say which operation flips z.
   * This is harmless: no later step uses the sign of z.
2. **§2.2, `diag(1,p)` subcase.**
   * The displayed `z=2s−2Kx=−2r+2Ky` mixes names: the original z with the exchanged-frame K (= original U). A direct
     computation in the exchanged frame gives off-diagonal `2Kx−2s`. Rename, or write "up to the sign of z".
   * Similarly, state that `σ=−1` in the exchanged frame, because `D₀=−diag(1,p)` in the 1-mod-4 lift.
3. **§1.**
   * Write `m_f j_f=m_g j_g` rather than "the same `j(i+k−l)`".
   * Add a one-line reason why both V and W are nonempty: `c=` midpoint or `c+d=` midpoint is the excluded
     after/before case.
   * Mark the converse half of Lemma 1 (forward reference to §4) as unused by the Theorem.
4. **§0, "at every first drop".** §5 acts on the **cost-two output**, that is, the drop 2→1. "First drop" reads as
   3→2. Reword, for example to "at every drop from the cost-two output (both ends and the middle triple)".
5. **§5, "(1,290,29) cannot be a whole-triple replacement by §3".** This follows immediately from comparing words.
   The substantive point is that the López pair is not a pair of independent triple replacements. Drop or rephrase
   the §3 citation.
6. **§2.1 (optional clarity).**
   * State once that `II₁` enters only at the `z=2` negative center, so the unequal-run exclusion "at any n" is
     conditional on that.
   * State that the exit test uses `M`: f-chart → original g-chart, with the original side `[1,∞]` the normalized-A
     exit.
7. **Review line:** fill in after these fixes. Suggested scope: §§1–3 algebra and geometry by hand, §5 tests 1 and 3,
   §6 replay. §4 read only.

## What I did not check
* LOAN §2: median and rectangle feasibility. Used as cited.
* THREE §8 / (15) at positive sign: by reading only.
* HALF §5's geometric deletion: taken as reviewed in `REVIEW_HALF_OPUSC.md`.
* EISEN §§8,10 slit geometry beyond the endpoint test.
* §4's converse: read; the run case analysis was checked informally.
* §5 test 2: by symmetry only.
* §5's "remaining fixed-p test" paragraph: heuristic, read only.
* Whether shortest cost-3 negative midpoints exist at 7681. The claim is about failure of the first step, so it is
  immaterial.
* No graph or `L(M)` computation of my own. Shortestness of the 3361 instance is HALF §6's.
* No sweep over many primes.

## Replay
These are scratch scripts in `/tmp/drev`, not committed. Each runs under 13 s at about 36 MB, one process, under
`uv run --offline --no-project` (plus `--with sympy` for `sym.py`).
* `sym.py`: symbolic checks of §2.1 (the identities, (4) and the full matrix equation), §2.2 (3), and the (6)
  subcase matrices.
* `bf21.py`: the §2.1 sweep described above.
* `c1.py`: the `(x,y)`-first enumeration of C=1 packets with `gDrx<p`.
* `tri.py`: exhaustive independent triple replacements on the 3361 cost-3 and cost-2 words; the check is `DF′=o(G′)D`.

## S1 — delta recheck of `b246aa709..460f5c4b0` (single commit `460f5c4b0`, note only, +25/−17)

**Final verdict on `460f5c4b0`: ACCEPT.** The review above was at `b246aa709`, with verdict ACCEPT-WITH-FIXES. This
supplement covers the delta only. Fixes 1–7 are applied, and the sign and geometry passages are now correct.

**Fix 1: local coordinate changes (new §2 block).**
* Tape exchange `τ(N)=pEN⁻¹E=[a,−c;−b,d]`. Checked in sympy:
  * `τ` is involutive;
  * `τ(o(Y)⁻¹NX)=o(X)⁻¹τ(N)Y`;
  * `τ` fixes `D` and `diag(1,p)`, and it keeps the 1-mod-4 diagonals.
* `E` (anti-Möbius `x↦1/x̄`) preserves Q. It sends the f exits `[0,1]`, `[∞,−1]` to `[∞,1]`, `[0,−1]`. These are the
  original g exits for normalized A and B, matching my §2.1 check. So the open overlaps and the legal steps transfer.
  This is the local justification I asked for.
* Star keeps z. `τ(Nᵀ)=[a,−b;−c,d]` (reflection `x↦−x̄`) negates z. This corrects the old "reversal flips z" and
  makes it precise.
* Color exchange: `SMS⁻¹=[K,−z;−z,U]` and `SDS⁻¹=diag(1,p)`, both checked.
  * `SE=−ES` holds.
  * The signed endpoint stays `σM` in the renamed variables, so `σ=−1` at n=3. This agrees with my own lift
    computation in the main review, where `S⁻¹DS⁻¹=−diag(1,p)` absorbs the sign.

**Fix 2: §2.2 `diag(1,p)` subcase.** It now reads `−M=B^yA^s diag(1,p)B^rA^x`, with the off-diagonals of −M equal to
`−z=2s−2Kx=−2r+2Ky`. This matches my product exactly: lower-left `2s+2x(p−4rs)`, upper-right `−2r−2y(p−4rs)`, with
`p−4rs=−K`. ✓

**Fixes 3–7.**
* §1 now says `m_f j_f=m_g j_g`, gives the reason V and W are nonempty, and marks the converse as unused. ✓
* §2.1 states the chart direction and names the single use of `II₁`. ✓
* §5 example: rephrased by explicit word comparison. ✓
* The Review line describes my coverage accurately. ✓

**Other delta.**
* §0 now says "The possible first steps are exactly the contacts to cheaper positive centers in §4." This is
  slightly strong. §§2–3 give first step ⇒ contact. §4 gives contact ⇒ a first step from **some** lifted shortest
  approach, not from every given approach. §4's own wording ("identify … with") is fine. *Optional* rewording: "each
  first step is such a contact, and each such contact is realized from some shortest approach (§4)". This is not a
  blocker.
* §4 now uses HALF (8) alone for the claim "two or four". ✓
* §5's f-locality claim follows from EISEN (7) only, and the "Gap" paragraph is an honest contrapositive. ✓
* §6 CERTIFIED label. The coverage statement (two engines plus the reviewer x,y-first check, sharing the bound
  `gDrx<p`) is accurate for my `c1.py`.
* §6 new claims:
  * "No symmetric HALF §5 deletion at any winding at the six empty controls" is correct, since any such deletion
    exposes a `C=1` packet.
  * I recomputed all six direct Type II witnesses `p=4Cxy−(x+y)/g` in shell arithmetic: 13, 37, 97, 181, 193 and 7681
    all hold, with `g|x+y`.
* F4 rewording ✓. Triage BARRIER-SCOPED and STATUS delta none: unchanged and agreed.

**Not checked in S1:** the content of the Opus B review (`REVIEW_DELETE_OPUSB.md`) or the §§4–6 items it covers beyond
the lines quoted above. Nothing upstream was re-audited.
