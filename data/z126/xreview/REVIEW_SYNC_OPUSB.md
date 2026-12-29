# Hostile review B of z126 SYNC at `0e4154644` (Opus 5.5, cross-lab review of Astra work)

**Object:** `git show 0e4154644:notes/z126/SYNC.md`. The diff `a8389d655..0e4154644` touches only this note: no scripts and no data.
**Prerequisite read:** `git show f6bf5b9ce:notes/z126/CONTROL.md`, §§1, 3–5 line by line and §§6–7 skimmed. Also cited passages of SWITCH §§1–2, THREE §8 and FREEFORM §§12–13, and CORNERS §2.
**Verdict: ACCEPT-WITH-FIXES.** The deductions SYNC itself makes are sound. I found no counterexample and no gap that a short edit cannot close. The label is not yet sound, though (Fix 1): SYNC is in effect **PROVED rel. an unreviewed note**, CONTROL §4. That note is not even in the tree at `0e4154644`. No claimed proof of ES; nothing needed escalating.
**Triage:** I agree with NULL for forcing plus a structural supply lemma. That means a WAVES line only. **STATUS delta: none** (agreed).

## 1. What is claimed

The setting: a large prime `p≡1 (4)` and the index set `I={(u,s): 0<4us−p≤c_ε√p}`. SYNC claims paths `H_i:O→M`, all ending at one negative Fricke-fixed midpoint M, with these properties:

- every `H_iH_k*` is a directed O-return of one common odd winding `j≪p^ε`;
- its starts are exactly `(u,s)` and its finishes `(t,v)`;
- it has no internal O visit under any retiming.

The mechanism:

1. **Equalize switch counts with loops at M.** Each loop has the form `B_l=C·Q_0*·Q_l·D`, a detour through the *other* portal E. Here `Q_l=σP_l` is the colour-exchanged copy of the arm `P_l`, so `w(B_l)=a_l+const`.
2. **Concatenate.** `H_i` is `P_i`, then one loop for each distinct switch value other than `a_i`, then L.
3. **Protect the long runs.** The long A-runs of the σ-copies inherit their protection from the arm's B-runs: on those B-runs there is no projected E.

## 2. Line-by-line audit of the main chain

**(a) Midpoint and cells (§1).**
- `σM=SMS⁻¹=[−K,−z;−z,−U]`. This matches the involution `(U,K,z)↦(K,U,−z)` (replayed numerically).
- σ commutes with transpose (replayed), so M and M′ are both star-fixed.
- The intersection step is valid: good M has density >2/3, good σM has density >2/3 since σ is a bijection of the list, so both hold on >1/3.
- `U,K≪√p` follows from `Im((z+i√p)/U)=√p/U` being bounded below on the compact.

**(b) Loop L has both letters on both tapes.**
- For a loop at M, `Y=MXM⁻¹`. If `X=A^a` then `Y₂₁=2aK²/p`; if `X=B^b` then `|Y₁₂|=2bU²/p`. I checked both entries exactly, in rational arithmetic, on all 62 negative midpoints with `U<200` at p=10009.
- Since `p∤2aK²` for `a<p` and `K<p`, no pure power is possible. The same holds for the g word via `M⁻¹`.
- Correct. The sheet change only guarantees that L is non-empty.

**(c) Winding synchrony (§3).**
- Every seam has fixed letter names on both sides:
  - P|B, B|B and B|L are all L|L seams, and there are (number of loops + 1) of them, independent of i;
  - inside a loop: σL|Q₀*, then Q₀*|Q_l at E (B meets B on both tapes, so no switch), then Q_l|σL.
- The loop count is (#distinct values − 1), also independent of i.
- So `w(H_i)=Σ_reps a + const`, and `w(H_iH_k*)=w(H_i)+w(H_k)+c_M`. The M-seam contributes `[ℓ_f≠ℓ_g]` on both tapes, a constant.
- Correct, including the case with no loops.

**(d) Odd sign.**
- `H_iH_i*` is "path to M, then its star", exactly as in the existence proof of THREE §8.
- The relative matrix at the end of `H_i` is the downstairs cell matrix M (FREEFORM §9: "the relative matrix determines the cell downstairs"). M has diagonals `−U,−K≡1 (4)` and is negative definite.
- `Dγ=YMYᵀ` then has negative diagonals, so the winding is odd. Constancy carries this to every pair (i,k).
- The χ-sheet of L plays no role downstairs. Correct.

**(e) Projected portals, derived independently.**
- I derived the conditions from `DX=(JGJ)D` (O) and `DX=(JGJ)D′` (E), with normalized G:
  - projected O on either tape is **lower-left ≡ 0 mod p**;
  - projected E on either tape is **lower-right ≡ 0 mod p**.
- The two conditions have the same form on f and on normalized g. So the remark "exchange u and s" is legitimate.
- After `A^uB^v`, the lower-right entry is `1−4uv`, as in the note.
- Within a σ-copy that starts at an **actual** E with prefix W: `W₂₂≡0` and `W₂₁≢0` (since det W=1). Then the lower-left entry of `W·B^{u}A^{n}` is `≡W₂₁(1−4un)`. So the test depends only on the post-E segment, even though E lies strictly inside the merged runs `B^{s₀+u_l}` and `B^{u₀+s_l}`. This confirms "starting it at the actual E cell".
- For reversed copies: `rev(W)=J Wᵀ J` (replayed on 200 random words). So `rev(S)₂₁=S₂₁`. On an O-return F, a prefix P is upper-triangular mod p iff its suffix `P⁻¹F` is. The star reading is therefore exact.

**(f) Arithmetic of protection.**
- `dv≡s (p)` with `(s,d)=1`, `d≥3` and `0<s<p`, so `v≥(s+p)/d`.
- The run bound (1) matches CONTROL (6): `2k=a+T/h+O(1)` with `a=2s/d`, and `2l∈[b+3,b+5)` with `b=2u/d`. Since `h>3−ω>2`, the bound is below the first projected E by at least `(11/12)p/d−O(p^δ)≫√p`.
- Replayed: every prime `p≡1 (4)` in `[100001,100400)` plus 1000033 and 10000141, every `d≤√p`, every ordered factor pair. Each time the first projected E index is `≥(s+p)/d`. The minimum margin over the arm bound is `≈1.004√p`, at `p=100169, d=315, (u,s)=(25121,1)`.

**(g) No internal O.**
- Any formal split puts both prefixes in projected O. Its second return has `4rt>p` (from `E₁₁>0`), so one of the two A-runs containing the split has length `>√p/2`. That run is internal: both pieces contain B on both tapes.
- The candidate long internal A-runs are exactly the σ-copy runs in `Q_l` and `Q₀`, read forward from E, and in `Q_l*` and `Q₀*`, read via the star. All of them are protected.
- Short material merges within O(1) pieces, because L and σL contain both letters. So it totals `O(p^{2δ})=o(√p)` with `δ<1/8`.
- I looked for further long A-runs: in the P_i, the arm tails, the connectors, and the B-merges at E. There are none.
- The argument is purely algebraic, so it covers *all* retimings and indeed all formal splits.
- A consequence the note could state: combined with the SWITCH §2 portal lemma, these returns have **no internal projected O on either tape at all**. Otherwise retiming would give an actual O visit, which the argument excludes. This is consistent, not a contradiction.

**(h) Small items.**
- d=3 is present and `(p+3)/4` is integral.
- I is closed under interchange.
- `j≪p^{2δ}≤p^{2ε/3}`.
- The number of distinct values is `O(p^δ)`.
- Under star, a run's letter names are kept and only order and tapes change. Hence the finishes `(t,v)`. Correct.

**(i) The §4 and CONTROL §5 example.**
- `p=231961` is prime and `X=57997` has divisors `{1,59,983,57997}`.
- Their residues mod 27 are `{1,5,11}`, and `p≡4 mod 27`.
- No ordered pair (u,w) satisfies `u+w≡0` or `u+pw≡0 mod 27`. Replayed.

## 3. Required fixes

1. **Label and dependency (§0 Label, Review; blocking for promotion).**
   - CONTROL at `f6bf5b9ce` lives on `side-agent/z126-control`. That commit is **not an ancestor** of `0e4154644`, so `notes/z126/CONTROL.md` does not exist in this tree and the link `[CONTROL](CONTROL.md)` is dead.
   - CONTROL's own §0 says "Review: none (author self-check)".
   - SYNC's load-bearing inputs are CONTROL §4: the arm (6), its run sizes, the ordinary clearance of the arm endpoints, and the normalized-letter claim after undoing S.
   - The label should read "PROVED rel. CONTROL §§1,4 (unreviewed, at `f6bf5b9ce`) …". Either integrate and review CONTROL §4 first, or land SYNC together with it.
2. **§2 bound (1).** Give the merger term explicitly as the (14) connector letter count `≪p^{4ξ}log p⊂O(p^δ)`. Also cite where CONTROL §4 shows that the normalized g run after `A^s` is a **B** run: (6) is stated in the original chart as `B^(−l)` before the S undoing.
3. **§2, projection inside long paths.** Replace "taking the star of the path" with the two-line algebra in 2(e):
   - projected O/E mean lower-left/lower-right ≡ 0 on both normalized tapes;
   - at an actual E, `W₂₂≡0` and `W₂₁≢0`;
   - `rev(W)=JWᵀJ`, and on a return a prefix is upper-triangular mod p iff its suffix is.

   State that the E seam lies inside merged B-runs and that only the post-E segment enters the test.
4. **§3, odd sign.** Say explicitly that `H_i` ends at the downstairs relative matrix M itself (THREE §8 / FREEFORM §9), so that the THREE argument for "path then star" applies verbatim. Also say that the χ-sheet of L is used only for non-emptiness.
5. **§1, order of choices.** Spell out the combined order: `J_*` covers the FREEFORM §12 witnesses (f=x, g=Sx), their σ-images and the CONTROL §4 arm compacts; then θ; then `r₀`; then α<1/3; then `T₀` (hence `c_ε`); then p large. As written, "choose the hierarchy to handle also …" leaves the order implicit.
6. **Wording (minor).**
   - "Since I is closed under interchange, the finishes are independent" should say that k ranges over all of I independently of i.
   - In the Result line, add `e≡3 (4)`.

## 4. Coverage

- **Checked:**
  - all SYNC deductions, line by line;
  - the portal conditions, rederived;
  - concatenation, star and σ bookkeeping;
  - the seam and switch accounting;
  - the parity transfer;
  - protection and the split argument;
  - the arithmetic (§2(f)) and the 231961 example.

  Scratch: `/tmp/tmp.AKKBPfPRPP/replay.py`, under 1 GB and under 90 s.
- **By reading only (accepted inputs, not re-proved):**
  - CONTROL §4: arm (6), clearance and uniformity;
  - FREEFORM (14) and §12 (Duke);
  - EISEN §13 (σ is an automorphism);
  - THREE §8;
  - the SWITCH §2 portal lemma.
- **Not checked:**
  - CONTROL §§2–3 and 6–7 and its script;
  - any finite construction of an actual SYNC family. None is possible at small p: the result is asymptotic and has no effective `c_ε`.
