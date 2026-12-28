# REVIEW_EXIT_OPUS — hostile cross-lab review of `notes/z123/EXIT.md` @ aabfde090

Reviewer: Claude Opus (Pi side agent z123-rexit). Author lane: Astra. Diff `d9d8e4c6e..aabfde090` contains only `notes/z123/EXIT.md`: no scripts and no data.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor and concern form and scope wording. I found no mathematical error in the main deductions. There is no CLAIMED proof of ES and no major flaw. **Triage NULL is acceptable.** A defensible alternative is BARRIER-SCOPED, as one FRONTIER §6 line: "rotating to the opposite portal T gives a return cheaper than √p/2 only at near-square primes `p=4t²+2d−a²`". STATUS delta: none (agreed).

## 1. What was checked, and how

**Hand re-derivations, line by line:**

* **§1 identities.** I checked `R⁻¹DR=T`, `R⁻¹ER=T′`, `R⁻¹AR=A⁻¹S` and `R⁻¹BR=B⁻¹S` (projectively), `SAS⁻¹=B`, `R²=−2S`, `SR=RS` and `ST′S⁻¹=T`. All were also verified by exact integer arithmetic.
* **§1 rotation (1).**
  * Letter update rule: an f letter c at index i becomes `S^i c⁻¹ S^{−i}`, and a g letter b at index j becomes `S^{j+1} b⁻¹ S^{−(j+1)}`. I re-derived both. Switches and repeats are exchanged, and every traversal reverses.
  * Integrality and level. Writing `X′_i=R⁻¹X_iRS^{−i}` gives `M′=Y′_j⁻¹ T X′_i` with `X′,Y′∈Γ(2)`, so integrality and level hold.
  * Overlap and crossings. `Q∩M′Q=S^jR⁻¹(Q∩MQ)`, so open overlap is preserved. For crossings, the new f side is `S^iR⁻¹s = Q∩a′Q` with `a′` the updated letter, so the crossed side is exactly the side of the transformed letter. This confirms the note's "checked in the source tile" sentence.
  * Endpoints. The equal tape-length parity between portals follows because T and T′ are ≡ I mod 2. An O→O leg of even lengths maps to a T→T walk. An O→E leg of odd lengths maps to T→T via `ST′S⁻¹=T`. An O→E leg of even lengths maps to T→T′, which confirms the §3 remark on 577-type legs.
  * Forced letters at T (outgoing B,B and incoming A,A). Re-derived from the O letters under the rule.
* **(2)/(5) cost bookkeeping.** `4t = L−s` follows from repeats being exchanged with switches, plus 2 at the A→B seam on both tapes. This gives `t=L/4−r` for O returns and (3) `t=l/2−r`.
* **§2 rotated center.** `R⁻¹[−U,z;z,−K]R = [−(U+K)/2−z, (K−U)/2; (K−U)/2, −(U+K)/2+z]` (computed).
  * Both diagonals are ≡ 3 (4) in both cases, `4|z` and `z≡2 (4)`; z is even because `UK≡1 (4)`.
  * The strict midpoint inequalities are equivalent to `|z|<min(U,K)`.
  * l is even because `(K−U)/2` is even.
* **§3 theorem.**
  * Slope products: `x21/x11 · y22/y12 = p` in both the H case and the H′ case; I recomputed both (they are easy to mis-index).
  * Bounds: `4us₀>p` gives `4us₀≥p+3` (residues mod 4), hence `u+s₀≥√(p+3)`. Then (5) gives the bound, the unit interiors for `4t²<p`, and uniqueness of t, since the window `((√(p+3)−1)/2, √p/2)` has length < 1/2.
  * The word matrix `A^u(BA)^mA^{w−1}` and relations (6) and (7). I expanded `klxy` via `K₀,B₀,H₀,a`.
  * O→O case: `x+y≡0 (4g)` and a odd; `B₀≥1` would make the right side negative; so `k=l=1` and (4) with `d=t/g`.
  * O→E case: `H₀<1` forces `x=y=g=B₀=1` and `p=4t²+1`, with even tape lengths. This contradicts the odd lengths required for a T return, so the cross leg is excluded.
  * Converse construction `x,y=2t±a`.
* **§4.**
  * `UK−z²=p`, `U,K≡3 (4)`, and `d≡3 (4)` for odd g.
  * d is odd for every solution of (4) by `p≡1 (8)`, `a<d` and `(a,d)=1` (a common factor would divide p).
  * The opposite cell has diagonal d and off-diagonal `d−a`.
  * At `p=4t²+1` one gets `d≡1 (4)`, and `2d−a²≡5 (8)` holds for odd g.
* **§5.**
  * `p+a²=U(U+K−2|z|)` for U ≤ K.
  * The Type I tuple `(1,b,a²,D₀)` satisfies WINDSEMI (2) I, and the three denominators sum to 4/p.
  * The a=1 "always works" claim holds: `b=U+K−2|z|≡6 (8)` and `V=U≡3 (4)`.
* **Gap paragraph.** The arithmetic at 3361 checks: t ≤ 28 and `3136+55<3361`.

**Exact replays** (`/tmp/exit_check.py` and `/tmp/exit_enum.py`: uv, `ulimit -v 2000000`, one process; not committed per instructions):
* **Matrix identities.** All §1 identities above hold at p ∈ {17, 41, 73, 577, 21622801}. The rotated generic cell was checked at three forms.
* **Construction of §3.** Covers **all 57 solutions of (4)** at primes p≡1 (8) below 20000. For each one I checked:
  * `HX=YH` and `p|x21` (so `γ∈Θ`);
  * T-cost = t exactly;
  * equal even tape lengths `2t+2g`;
  * for all 32 odd-g cases, the §4 prefix words give relative matrix exactly `−[U,z;z,K]` (8) with `0<z<min(U,K)`.

  This includes the §5 example (g=15) and 577 (g=12).
* **§5 example.** Checks at `p=21622801`:
  * p is prime (trial division) and ≡ 361 (840), so it is Mordell-hard.
  * `(t,d,a)=(2325,155,3)` satisfies (4), with `U=69751`.
  * `b=62` gives `e=7`, `V=348755≡3 (4)` and `D₀=610321=367·1663` (both factors prime).
  * The 4/p identity holds exactly, with denominators `818204670805502, 5492889, 340559118`.
  * Both SWITCH turns `(367,103106)` and `(22754,1663)` have `(4uv−1)/p=7`, are below H, and satisfy `e|k(1+b), m(1+b)`.
* **Bounded enumeration**, one independent check of the §3 "only if" algebra and the bound. Space: all positive A-starting f words with ≤ 7 runs and T-cost ≤ ⌊√p/2⌋+1, with decoded normalized g words, for the 12 primes p≡1 (8) up to 281. Results:
  * zero violations of the bound `4t≥2√(p+3)−2`, of equal parity, or of `4 | L−s`;
  * no O→E leg of odd length below √p/2;
  * the cheap costs equal the predicted (4) set at every prime except 257;
  * at 257 the predicted leg (g=8) needs 17 runs, which is outside the search space. This is not a counterexample, and the construction check above covers it.

## 2. Not checked (explicit exclusions)
* **Inherited realization layers (assumed, not re-verified).** These are THREE §8's row-line cell criterion applied to T, T′ and the rotated cells; MINWIND §5's "equal relative matrix ⇒ same cell"; EISEN §10's geodesic realization of the constructed γ ∈ C; retiming of simultaneous crossings; cusp truncation and the cut trees in Z; and the SWITCH §§1–2 signed-walk realization in §5.
* **§2 oddness of t by trace sign.** Read only; it relies on EISEN §6 sign conventions and Fricke's equal-switch claim. The §4 family is consistent with it (t odd whenever g is odd), but the general argument was not replayed.
* **"Strict for Y" in the slope bound.** Read only. Only one strict inequality is needed, so this does not matter.
* **Large unit-interior families.** A wider replay, with unit-interior words up to `m≈4t` at p<6000, exceeded my time budget and was **killed without output**. No result from it is claimed.
* **§4's "joining by generic geodesics gives exactly these prefix words"** and the "may give an actual descent" remark: not checked, and both are informal.

## 3. Required fixes (by location)
1. **§0 Result.** "a small centered divisor then pays Type I" reads as unconditional. Rewrite it as "*if* a centered divisor b of `p+a²` satisfies (9), it pays Type I". Add that (9) is not shown to hold at any center in general.
2. **§5, (9) parenthetical.** "(thus at (8) it suffices to take `b=2dw`, `w|U`, `w≡1 (4)`)" suffices only for the residue conditions `b≡2` and `V≡3 (4)`; `a²|b+1` is still required. The worked example uses `b=2d/5`, which is not of the form `2dw`. State the general admissible form (any `b|2dU` with `b≡2 (4)`, `V≡3 (4)` and `a²|b+1`) and label the example accordingly.
3. **§3 title, §0 screen.** "exact floor" / "the sharp bound": the bound `4t≥2√(p+3)−2` is proved, but it is attained only up to the unit-interior case, and only inside the (4) window. Say "lower bound; equality structure classified below √p/2" instead of "exact" or "sharp".
4. **Notation clashes.** Rename the winding `g=t/d` (for example ϖ), since g is already the tape name: "normalize g" and "winding g" appear in the same theorem. Also disambiguate:
   * the l of §2 (length) from the l of §3 (coprime factor);
   * the letter D (`diag(p,1)`) from the d of (4);
   * the cost t from the portal T.
5. **Example replay.** The note has no script or data. Either add a short replay (`scripts/z123_exit_check.py`: identities, the (4) construction and the example) or mark the example arithmetic "hand/one-engine". The example's "hard prime" should say "Mordell-hard (≡361 mod 840)".
6. **F1 screen (minor).** "z a unit" is assumed. At an odd-square or composite level, `gcd(z,U)>1` is not excluded by the stated argument. Add "for `gcd(z,U)=1`", or give the reason.
7. **§3 slope sentence (cosmetic).** "strict for Y, whose first B-run contributes": X's inequality is strict too. Say "strict (one suffices)".

## 4. Scope and labels
* The label "PROVED rel. EISEN/MINWIND/THREE/SWITCH" is appropriate for §§1–4, given the inherited realization layers.
* §5 is elementary and correct as a *sufficient* condition, as are the stated falsifier screens (F2–F4 are fine).
* The scope (`p≡1 (8)`, full graph, not ES, not eventual ES) is stated correctly.
* The note correctly says that neither a cheap T return nor (9) is supplied at a general center. The §3 classification makes cheap T returns very sparse: `4t²<p≤4t²+2t−1`, and only when (4) holds. It is a negative, method-scoped result for the "rotate to T" route, consistent with NULL or BARRIER-SCOPED.
