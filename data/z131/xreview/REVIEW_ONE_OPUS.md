# Hostile cross-lab review of z131 ONE (§1 Type I lock, §2 worked example) — Opus

Reviewed: `notes/z131/ONE.md` at `59c12d9bd` (the diff `a0563abc2..59c12d9bd` touches only this note; no scripts or data).
Reviewer: Claude Opus (author lab: Astra/GPT). Scope of this review: §0, §1 (theorem, proof, remarks) and §2
(the worked example), **only at this checkpoint**. No other stages, notes or later commits were reviewed.

**Verdict: ACCEPT-WITH-FIXES.** §1 is correct as stated. I checked it line by line and found no gap. §2 replays
exactly, and an exhaustive divisor search confirms all three exact minima. The fixes concern one wording that
inverts the logic ("only if"), the minimizer set and credit at the Type I lock, which the note leaves unstated, and
how much the example demonstrates. Triage NULL (partial transfer) is right; STATUS delta none is right. Not CLAIMED;
no ES proof or disproof is asserted or implied.

## 1. §1 Theorem: line-by-line check

Setting: p prime, p≡1 (4), direct k≡3 (4), 0<k<p, x=(p+k)/4. Since `(x,k)|(p,k)=1`, we have `(x,k)=1`; this is used
throughout (the note states it once).

* **Exhibited lift.** `G=x/(dy)` is an integer since `dy|x`. `4Gu²=4x·dH²/y=4xq/y`, so `y(1+4Gu²)=y+4xq≡y+pq≡0 (k)`.
  Since `y|x`, y is a unit mod k, so `k|1+4Gu²`. ✔ `D=(dH,dy)=d·(H,y)=d`, because `(H,x)=1` and `y|x`. Credit
  `GD=x/y`, debt H. ✔
* **Competitor reduction.** For any lift write `x=G D V`, `u=D h`; then `(h,V)=1` automatically. I: `V(1+4GD²h²)=V+4xDh²≡V+pDh²`,
  and multiplying by q gives `qV−yDh²` (a necessary condition only, which is all the proof needs). II: `V(p+4GD²h²)≡p(V+Dh²)`,
  and p is a unit, so `k|V+Dh²`. ✔ (2) holds.
* **I equality.** `dH²V=yDh²`. `(yD,H)=1` because both divide x. Hence `H²|h²`, and `h≤H` gives `h=H`: a Type I tie. ✔
* **Dichotomy.** I nonzero: `|qV−yDh²|≥k`, so `qV≥k` or `yDh²≥k`. II: `V+Dh²≥k`, so `V≥k/2` or `Dh²≥k/2`. Both cases
  are covered by "V≥k/(2q) or D≥k/(2yH²)" (lossy but valid). ✔ The note does not spell out this unification; see minor fix m2.
* **Case V large.** `4Gu²=4xDh²/V≤4x²H²/V²≤16q²x²H²/k²`, using `D≤x/V`. I is then excluded by (1)'s first line,
  which is stronger than needed. II: `q(p+4Gu²)≡4qGu²−y`. Both terms are `<k` by (1) (this is why (1) carries
  q³ and `+y`), so `4qGu²=y` would be required, and that is impossible by parity. ✔
* **Case D large.** `GV²=xV/D≤x²/D²≤4y²H⁴x²/k²`, using `V≤x/D`. Multiplying by `4qGV` with `4x≡p`, `pq≡−y`: I becomes
  `4q²GV²+y²h²`, which is positive and `<k` by (1)'s second line. II becomes `4qGV²−yh²`. Its terms are `≤16qy²H⁴x²/k²` and
  `≤y²H²`, both `<k`, so equality is forced. Then `H²|yh²` gives `h=H` and `4dGV²=y`, which is impossible. ✔
* **Size remark.** With `d,y,H,x/k≤p^.05`: `q≤p^.15`, `k≥p/(4p^.05)`. The first left side is `O(p^.65)` and the
  second `O(p^.7)`. ✔

Conclusion: the unrestricted minimum is exactly H. Every minimizer is Type I, and no Type II lift has debt ≤H. Neither
squarefreeness, a bound on u nor any roughness is used. **Correct.** H>1 is used only to keep the statement non-vacuous:
at H=1 the lift is the classical `k|p+1` ES solution.

**What the proof does give but the note does not state (fix M2).** The ties are exactly `dV=yD`, `h=H`. So every
minimizer has `Gu²=xdH²/y` and credit `x/V` with `V=yD/d`. For `d=y=1` the minimizers are `G=x/D², u=DH` with `D²|x`,
`(D,H)=1`, and their credits are `x/D`. They are not all of x. The sentence "In the case d=y=1 the credit is all of x,
so this configuration can absorb any of its divisors" is true **only for the exhibited lift**. §0's "Credit is for
the exhibited lift, not every minimizer" hedges this, but it should be made exact, as CHARGE §3 does for its lock
("every minimizer has credit a multiple of gD"). At the §2 example there are in fact three minimizers (below).

## 2. §2 worked example: independent replay

Scratch directory `mktemp -d` (`/tmp/z131one.QK3zWv`). Each script used `uv run --offline --no-project` (sympy where
needed), `ulimit -v 2000000` and `timeout ≤90`, ran as one process, and took under 10 s.

* **Primality of p.** p is 176 bits (`p<2^176`). `v₂(p−1)=144` and `840·2^140|p−1` ✔. `11^((p−1)/2)≡−1 (p)` ✔.
  `p≡1 (840)`. By Pocklington's argument every prime divisor is `≡1 mod 2^144`, which exceeds √p, so p is prime. ✔
  "p<2^280" is true but loose; see minor fix m3.
* **Levels.** I computed `k₀=(p+4·26²)/163`, `k₁=(p+4·572²)/103` and `k₂=(169p+1)/470`. All three are integers, `≡3 (4)`,
  lie in `(0,p)`, and have `4|p+k`. ✔ The x/k ratios are 41, 26 and 0.945.
* `(26,x₀)=1` ✔ and `(572,x₁)=26` ✔, so `(W,credit)` is (26,1) and (22,26). CHARGE §3 (2) holds at both levels with `g=1`,
  `R=U²` ✔. At k₂ the note's x₂ matches exactly ✔. `22|x₂` ✔, `(13,x₂)=1` ✔, `k₂|169p+1` ✔, `k₂|1+4x₂·13²` ✔, and ONE (1) holds
  with `d=y=1,H=13` ✔.
* **Exhaustive exact minimum (independent of both proofs).** I factored with sympy:
  `x₀=3·809·P₄₉`, `x₁=2·3·5·13·31·55685551·P₄₁` and `x₂=2⁴·11·P₅₁`. The large cofactors pass sympy `isprime` (BPSW). I
  then enumerated every `G|x`, every `D|x/G` (`V=x/(GD)`), every `h≤H` with `(h,V)=1`, and both T, testing `k|T+4GD²h²`.
  This covers every lift with debt ≤H; there are 27, 2,187 and 135 (G,D) pairs. Result:
  * k₀: the only lift with debt ≤26 is II, G=1, D=1, debt 26, credit 1. ✔ The lock is unique, as CHARGE says for D=1.
  * k₁: the only lift is II, G=1, D=26, debt 22, credit 26. ✔ It is unique.
  * k₂: the minimum is 13. It is attained **only** by Type I and has **three** minimizers: `(G,D)=(x,1),(x/4,2),(x/16,4)`
    with credits `x, x/2, x/4`. This matches the tie set derived above, and all three credits contain 22.
  The exhaustiveness relies on BPSW primality of the three cofactors. It is not a proof, but the §1 and CHARGE
  proofs make that moot.

The "(1,26)→(26,22)→(x₂,13)" chain and "the preceding debt enters the next credit in full on both steps" are therefore
**confirmed** for the exhibited lifts. At k₂ the claim also holds for every minimizer.

## 3. Substance: what the example does and does not show (fix M3)

Hostile point: at a Type I lock with `d=y=1` the credit bookkeeping becomes nearly vacuous. The credit is (essentially)
all of x. "Paying the old debt W" is just the single congruence `W|x`, that is `k≡−p (4W)`. The new debt H is chosen
freely, subject only to `k|H²p+1` with k large, k≡3 (4) and `(H,x)=1`. At the **same** p I found by a short search
(H<40, cofactors m=(H²p+1)/k<2·10⁵):

* `k=(9p+1)/139246` is a Type I lock with exact minimum **3**. The exhaustive search confirms a unique minimizer
  (I, G=x). No chain is needed.
* `k=(25p+1)/65206` has `22|x` and exact minimum **5** (unique minimizer, I, G=x). The search confirms it. So the
  example's second step could end at debt 5 instead of 13 with the same "debt enters credit in full" property.

This refutes nothing, since the note claims no minimum over levels and no supply. It does show that the strict
"whole-debt drops" in §2 carry no descent information at a fixed p. Exact locks at small debts are cheap and need no
predecessor. A single drop from debt 26 (or any start) straight to 3 is available. The only debt that matters, 1, is
excluded at such levels by construction (H>1), and its analogue is exactly the classical `k|p+1` family. The note's
Scope ("not a minimum over levels … not an asymptotic supply theorem") is honest. But §0's "two strict whole-debt
drops" and §2's closing sentences read as progress. They should say explicitly that at a fixed p lockable debts as
small as 3 occur directly, so the example illustrates bookkeeping only. A recurrence or descent measure built on these
locks has to control *which* H are forced, not merely exhibit drops.

## 4. Form, labels, screens

* **Label.** "PROVED rel. CHARGE §3 … and elementary arithmetic" is accurate. CHARGE §3 is elementary PROVED and has been
  reviewed by several cross-lab reviewers. §2 is a finite exact computation with no committed script. It is fine as hand
  arithmetic, but a replay script or the three k values would make it a replayable certificate (minor fix m4).
* **Scope** is precise and correct: the minimum is over both types, all credits and all lifts at the selected level,
  and is not taken over levels.
* **Screens.** F3: the proof uses primality only through `(p,k)=1`, which gives `(x,k)=1` and cancels p in II. This is
  correctly scoped ("prime p throughout"). F1: the theorem is a lower bound at one level, so odd squares do not falsify
  it. The F1 line about Type II launch primes refers to the example's CHARGE steps, which is fine. F2 and F4 are fine.
* **Triage** NULL (partial transfer) is agreed. STATUS delta none is agreed. Nothing here meets the STATUS test.

## 5. Required fixes

* **M1 (§1 Theorem, last sentence).** "these conditions are automatic as to the size inequalities only if
  d,y,H,x/k≤p^.05" literally asserts necessity. Rewrite: "The size inequalities in (1), not the divisibility
  `k|pq+y` or `(H,x)=1`, hold automatically when `d,y,H,x/k≤p^.05` and p is sufficiently large." Also drop "In
  particular", since it is not a consequence of the theorem.
* **M2 (§1, after the proof).** State the minimizer set: `h=H`, `dV=yD`, `Gu²=xdH²/y`, credit `x/V`. For `d=y=1` this is
  `G=x/D²` with `D²|x` and credit `x/D`. Qualify "the credit is all of x … absorb any of its divisors" as being for
  the exhibited lift only. A divisor W is absorbed by every minimizer only if `W|x/D` for all such D.
* **M3 (§0 Result and §2 end).** Add one sentence: at this p, direct Type I locks with exact debt 3 (`k=(9p+1)/139246`),
  and with debt 5 and 22|x (`k=(25p+1)/65206`), exist without any chain. So the drops illustrate credit bookkeeping,
  not descent.
* **m1 (§2).** Record that k₂ has three minimizers, `(x,1),(x/4,2),(x/16,4)`, all of whose credits contain 22.
* **m2 (§1 proof, "Otherwise either…").** Say in one clause that the bounds are the I bound `max(qV,yDh²)≥k` and the II
  bound `V+Dh²≥k`, unified lossily.
* **m3 (§2).** `p<2^176` (176 bits). The 2^280 bound is correct but loose.
* **m4 (§2).** Give k₀,k₁,k₂ explicitly or commit the ~30-line replay, so the example is a replayable certificate.

## 6. Coverage

Checked: §0 (labels, scope, screens, triage), the §1 theorem and every proof step by hand, and the §1 remarks. All of
§2 was replayed independently: the primality certificate; integrality, the residues mod 4 and ranges of k₀,k₁,k₂; the
gcds; x₂; CHARGE (2) and ONE (1); and exhaustive exact minima with their minimizer sets at all three levels (modulo BPSW
primality of three cofactors). I also ran the additional cheap-lock search of §3.

Not checked: CHARGE §3's proof (taken as reviewed), z130 FAN beyond confirming the shared p, priority or literature,
any asymptotic or supply question, any later stage or commit of ONE, and the consistency of master files (none are edited).
