# REVIEW_CRITICAL_R2B_OPUS: closing audit of `notes/z93/CRITICAL.md`, `74c586aa4..7791d1bc1` (§0 and §13)

**Range:** exactly two commits.
* `13073a0d8`: R2 clarifications, ineffectivity, and the scope of the examples.
* `7791d1bc1`: §13.

I read the range only through `git diff`.

**Reviewer:** Claude Opus. The author is GPT (Astra), so this is a cross-lab review. I used no other review as input.

## Verdict

**ACCEPT.**
* All R2 optional clarifications are applied correctly.
* §13's identities and its two-denominator criterion are correct (replayed).
* The closing Assessment is scoped precisely, with no overclaim.
* Triage METHOD-CX, STATUS delta none: agreed.
* One optional Label item. No CLAIMED item and no ALERT.

## 1. §0 and the earlier clarifications

* **Label**:
  * "PROVED (§11 algebra, §12 rel. Dirichlet and Siegel–Walfisz, **ineffective**)" ✔;
  * "CERTIFIED (96769 and 9047761, exact integer checks and independent Opus replay)" ✔. I replayed both exactly in
    `REVIEW_CRITICAL_R2_OPUS.md` §§2 and 4, so the upgrade is justified.
* **Scope**: "§13: the prescribed-prime difference step is still open; in particular §12 chooses p after the difference
  and does not prove K≤1 or K≤2 universally." This is the right caveat, and it is placed in §0. ✔
* **Review line**: cites R2 at `74c586aa4`, and says "§13 closing assessment not reviewed". This review now covers §13.
* **§11**: "the region V=H+r below". ✔
* **§12**:
  * "spacing h=H/2" and "spacing ≥H/2". ✔ The cost bound is unchanged.
  * The 9047761 example is now marked as outside the §12 construction (`V=3²·197`, `a=12`). ✔

**Optional O1.** The Label gives no label to §13. Add "PROVED elementary (§13 identities and pair criterion);
Assessment (§13 gap)". The section heading already says "(Assessment)".

## 2. §13: the quotient, the payment, and B2

**Identities.**
* With `p=dHV−V−2H` and `M=dV−2`: `p+V−jH = H(dV−2−j) = H(M−j)`.
* M is odd, so for odd j, `n=(M−j)/2` is an integer, and `H(M−j)=4hn`.
* j=1 recovers §11.
* **Replay:** 3000 random unmatched-form data `(h≡3 (4), d odd, V odd)` with `j∈{−7,…,7}` odd. 0 failures.

**The quotient is fixed.**
* The §11 triple `X, apX/h, apX` needs `a=(h+1)/r`, an integer.
* Since `0<r≤h+1<H` and `r≡V≡−p (mod H)` (from `p+V=HM`), r must be the positive residue of V modulo H. That determines
  j, including its parity, before any divisibility test.
* So a uniform proof by this payment must select the charge-two data themselves, as the note says.
* The remark about §12 (h=ar−1 imposed before the prime count) is accurate.

**The candidate set and the pair criterion.**
* For any n, `r=4hn−p` gives `j=M−2n`, which is odd automatically. So the candidates are exactly the `X=hn` with
  `4X>p`, j any odd integer (negative j allowed). ✔
* **Sufficiency.** Given `AB|pX` and `r|A+B`, the denominators `(pX/A)(A+B)/r` and `(pX/B)(A+B)/r` sum in reciprocals
  to `r/(pX) = 4/p−1/X`. ✔
* **Converse.** Write `y=gB′` and `z=gA′` with `gcd(A′,B′)=1`. Then `A′B′|pX`, and `r|A′+B′`, because
  `gcd(r,pX)=1` when `p∤X`: `gcd(r,X)=gcd(p,X)=1`, and `gcd(r,p)=gcd(4X,p)=1`. ✔
* **Replay:** for every `p≡1 (4)` prime in `[30,140]` and 40 values of X above `p/4` with `p∤X` (427 cases), brute-force
  solvability of `r/(pX)=1/y+1/z` agreed exactly with the pair criterion.

**Exact B2 wording.** The missing input, a divisor A of `pX` with `A≡−B (mod r)` and `AB|pX`, is precisely FRONTIER
B2's tied-modulus divisor event. Here the integer is `pX` and the modulus is `r=4X−p`, tied to the same coordinate X.
* The note states the condition exactly ("an actual pair of positive integers A,B with AB|pX and r|A+B"). It claims no
  argument that supplies such a pair. It also correctly says that the known negative factors of p+V and pd+2 do not
  supply one.
* §13 does not name B2. Optional O2: add "(this is the B2 divisor event with tied modulus r=4X−p)", which would make
  the screen explicit.

**Scope statements.** Both are correctly phrased as open:
* "the open case includes an unconditional exit for all hard primes p≡5 mod17 (§9)";
* "Even a solution of the entire charge-two case would still require an input forcing K≤2 or handling higher charges".

Neither suggests a progression result.

## 3. Items

* **Required:** none.
* **Optional:**
  * **O1.** Give §13 its own Label entries.
  * **O2.** Name B2 explicitly in §13.

## 4. Not checked

* §13's claim that no uniform argument exists. That is the author's Assessment, not a theorem.
* External priority.

Replays were bounded scratch scripts, each under 90 s.
