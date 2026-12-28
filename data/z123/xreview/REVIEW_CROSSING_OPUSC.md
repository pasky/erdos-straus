# Hostile review: CROSSING §8, second round (Opus, cross-lab)

Object: `notes/z123/CROSSING.md` at `73d5a7623`. Round-two diff `f48381591..73d5a7623`: §0 Result and Scope wording, one sentence in §7, and the new §8 "Arbitrary A edges without matching donor counts". The second round does not change `scripts/z123_crossing.py`.
Reviewer: Claude Opus (cross-lab review of Astra work). Internal review only.

## Verdict

**ACCEPT-WITH-FIXES.** Triage: **METHOD-CX / scoped descent** (§8 is a scoped sufficient condition, BARRIER-SCOPED at most). **STATUS delta: none.** That agrees with the note.

I found no mathematical error in §8. I checked every displayed deduction of §8 by hand. I also replayed the single-target content and the rectangle step in exact integer arithmetic. The required fixes are about form and scope. One of them is substantive for readers: case 1 of the theorem is *not vacuous* at the two-target slope level (§C below). So §8 is a real sufficient condition and not a near-closure. The note's "Residual question" route is weaker than it reads.

No CLAIMED proof. No major flaw.

## A. What I took as given (interface)

These come from earlier sections, which have separate reports. I used them only as stated:
* §6: all f exits of X cross all g exits of Y in a single case. The case is preserved by (9) and has the update rules stated after (10). Case 0 has at most one switched side, and at the last square `a,d>c`. In case 1 the target's preceding positive letter differs from the first letter of X, and its following letter is opposite to P's next letter. The shifted position is interior to the three-run positive tape.
* §3: the claim `B*<k−2D` in the 1–1 case, together with (3)–(5).
* §2: the open-cell rule and the descent step when one shift passes beyond the other.

I re-read the §3 claim for `j=1` to confirm the §8 assertion that it "uses only this crossing". The `i≥2` branch uses `v≥i+1` and (3). The `i=1`, `D<0` branch needs `W<R+S`. It holds only because `i=1<v` forces `v≥2`, so that `W=(R+S+Z)/v≤(R+S+Z)/2`. That is implicit but correct. The `i=1`, `D≥0` branch reduces to `(v−2)(3S−1)≥0`. Verified. So the transfer to §8 case 1 when X starts with A is valid.

## B. Line-by-line check of §8

**Case 0.** At `i=0`, with `C=N·A^s` and the frame `T=[[0,1],[1,1]]` (so `M_z=T·M_frame·T⁻¹`), one gets `c=R` and `d=2(D−sR)−R`. So §6's `d>c` is exactly `D>(s+1)R`. This is correct, and it is consistent with the exact value `D=(s+1)R+T` in (2). One gap in the wording: "the strict d>c in §6" should cite §6's "a,d>c using both sides".

**Case 1, g side.**
* The monotonicity of a and d along X under (9): correct.
* X starts with A ⇒ `a=B*`, `d=k−2D`, and `c=k` (from (4) in the frame). This contradicts `a≥d`. Correct.
* (13) as `T·[[−a,b],[c,d]]·T⁻¹`: verified symbolically.
* First A-run: `c₀=2D+2kR`, `d₀=c₀+R`, `a₀+b₀=R+2S`. Then `D>−R/4` gives `c₀>3R/2`, and `a₀<d₀`. Correct.
* (14): verified symbolically. Then `i=1` follows: `(2i−2)q<2(Z+D)<q+½`. Correct.
* The four inequalities on S follow from `b₀>0`, `a₀≥d₀` and `vW=R+S+Z`. Then:
  * `(4v−5)q<(4v+4)Z+1` becomes `(3v−6)q<v+2`, which is impossible for `v≥3`.
  * At `v=2`, `4Z=q+1` is forced. Then `S≥3Z`, which contradicts `5S≤15Z−1`.
  
  All correct.
* `v=1`: the expressions for `a₀,b₀,c₀,d₀` are correct. `4(Z+D)<q` holds in both sign branches (D is an integer, `D=pn−Ru`).
* Repetitions are excluded, so X alternates, has an odd number of switches, and (15) holds. That gives `b≤D+Z`, which is (12). Correct.

**Case 1, Y side.**
* Undoing a repetition at the last square needs `a>2c`, but `c≥c₀>a`. Correct.
* After one undone switch the state is `(a,b,c−a,d+b)`. A repetition would then need `a>2(c−a)`. This is excluded because `c−a≥c₀−δ≥2q−4D−2Z>q+2Z≥a`. Correct.
* Two undone switches, read at the first f exit of X, need `c₀−2a₀>0`. But `2a₀−c₀=2(D+2Z−b)>0`. Correct. This is where the full rectangle is used.
* `c>2a` at the last square excludes `Y=A`:
  * if `D′>0`, from `c=k′` and `a=k′−2D′` with `i′≥1`, we get `c<2a`;
  * if `D′≤0`, we get `c≤a`.
  
  Correct.
* (16) follows from (14) in the Y-own order `(d+b,b,c−a,a)`. Correct.
* `6a>5q′`: when `D′>0`, it uses `12v′D′≤q′−3−4(v′−1)q′−…<q′`. This needs `Z′,b≥1`, which is fine but not stated. Correct.
* `k≥3`: the exact value is `q′=kq−2(k+1)D−4Z+2(k+1)b`. It increases in k because `q−2D+2b>0`, and a decreases in k. So the note's bounds, which are weaker (`+4b` and `−2b` instead of `+8b` and `−4b`), are valid. The chain to `(17q−10−56Z+136b)/3>0` checks out, using `q+1≥4Z+12D+4b` (from `n≥1`) and `4Z≤q+1`. Correct.
* `k=1`: `q′=q−2δ`, `2(Z′−Z)=δ`, `a<2q′`, hence `i′=1`. Correct.

**Corollary.** "D≤R and v>1 on both targets suffice". Case 0 needs `D>R` on some side, and case 1 needs `v=1` on some side. Both D and v are intrinsic to the targets, so this holds at every placement. Correct, given §2 for the non-stall branch.

## C. Exact replay (reviewer scripts, not committed; one process, `ulimit -v 900000`, every run under 90 s)

1. **Target catalogue.** I parametrised by `(S,n,v,h,Z)`: S, n, h and Z each below 22, and v at most 5. Then I derived D, W, w, u and p from (3), kept primes `p≡1 (4)`, and checked `HF=±GH` directly. This gave 15 910 genuine single-A-loan targets.
   * There were 0 failures of the (3) identities, of `N(i)=±[[2D,−k],[−W,−2m]]` for `0≤i≤v` (including the B-run end used for (14)), and of `m=S+R−iW`.
2. **Slope-frame check.** I used every fourth target. For positions, I took up to 10 from each end of every A-run with A on both sides, plus all `A^uB^i`. I used `M_frame=T⁻¹·M_z·T` with the B exit normalised by `S₀`.
   * There were 0 failures of (13) in the first A-run, of (14), or of the case-0 identification `c=R`, `d=2(D−sR)−R` for `s≤3`.
   * I enumerated X up to length 6, requiring case-1 positivity at every exit and `a≥d` at the end. All 59 survivors had: last A-run, `i=1`, `v=1`, X alternating and starting with B, and (12) holding.
   * No first-run survivor and no `A^uB^i` survivor appeared, although both kinds of position do occur in case 1.
   * Single-side survivors with `X=BABA` and `BABABA` do exist. So the exclusion of `k≥3` genuinely needs the f target, as in the note.
3. **Rectangle check.** For each survivor I enumerated Y up to length 6 in reverse, requiring case-1 positivity at *all* (X-exit, Y-exit) pairs. In every case only `Y∈{A,BA}` survived. For every `k≥3` survivor, `5q′−6a>0`, as the note asserts. For every `k=1` survivor, `q′=q−2δ` and the predicted Z′ both held.
4. **Non-vacuity of case 1 (new).** I solved (14) and (16) for an f target with the same p and verified its closure `HF=±GH`. I then recomputed its own last-square frame after `Y=BA`. This gives exact two-target slope-level case-1 conflicts that satisfy every conclusion of §8, for example:
   * `p=5861`: g target `(S,n,v,h,Z,D)=(4,5,1,2,8,−4)`, equal to the f target. Last square `(a,b,c,d)=(71,4,205,71)` from both sides.
   * `p=11813`: `(4,7,1,3,8,−4)`.
   * `p=31981`: `(5,9,1,6,7,−3)`.
   * further cases at 56101, 75289, 90533, 101701 and 1328893.
   
   All of these have `δ=0`, identical targets, `D<0`, and `D≤R` on both sides; they escape only through `v=1`. I also spot-checked the §6 start-witness window (11) at the first crossing for `p=5861`, and it is satisfied. I did **not** build an actual P or check the full §6 witness and entrance constraints, so realisability by a P is open.

## D. Required fixes (by location)

1. **§8, symbols.**
   * k has three meanings in §8: `k=R+4iD` from (4) (used in "a=B*<k−2D=d" and "c=R′+4i′D′"), "k letters still to go", and "k switches". Rename the last two (for example κ for the letters to go and σ for the number of switches).
   * The index i is used both for `A^uB^i` and for the last-run offset. Distinguish them.
   * Also flag that S (switch matrix) differs from S (exponent), as was already done for c₀.
2. **§8 proof.**
   * Replace "(5)'s preceding equation" with the explicit `0<B₀=2iA*−R−2S ⇒ i≥1`.
   * Cite §6's "a,d>c at the last square" for case 0.
   * Say that the `k≥3` bounds use the monotonicity of q′ and a in k.
   * State where `Z′,b≥1` and the integrality of D (`v=1`) are used.
3. **§8 theorem and Residual question.** Replace "Neither case of the theorem by itself says the prime is unpaid" with a precise statement: case 1 is realised by genuine target pairs at the slope level, with same-p examples as in §C.4. Realisability by an actual P is not established.
   * Add that the identity `(h+1)Z=(h′+1)Z′` holds trivially for the symmetric `δ=0` pairs, so it cannot by itself exclude case 1.
   * Otherwise the suggested arithmetic attack reads stronger than it is.
4. **§0.**
   * Result: state the actual §8 sufficient condition ("D≤R and v>1 on both targets") instead of "§8's arithmetic test without any donor hypothesis", and say that its residual case 1 is non-empty at the two-target level.
   * Review line: update to cite the reviews once they are filed.
5. **§7 sentence (first-round fix).** It reads acceptably. I did not reprove it.

## E. Coverage and what I did not check

* **Checked:** all of §8 by hand. Exact replays of (3), (4), (13), (14) and the case-0 frame identification. The single-side X enumeration up to length 6 and the rectangle Y enumeration up to length 6, over the bounded catalogue described above (sampled every fourth target, positions capped at 10 per run end). The two-target arithmetic matches. The existing `scripts/z123_crossing.py`, which runs and agrees with the §5 tables.
* **Not checked:**
  * §6's geometric inputs (crossing of all pairs, the witness and entrance arguments, the at-most-one-switch rule in case 0), taken as stated.
  * The §2 open-cell rule.
  * Realisability of the §C.4 configurations by an actual P.
  * Targets outside the catalogue bounds. The hand proof covers these; the enumeration is only a falsifier screen.
  * §§1–5 and §7 beyond interface.
